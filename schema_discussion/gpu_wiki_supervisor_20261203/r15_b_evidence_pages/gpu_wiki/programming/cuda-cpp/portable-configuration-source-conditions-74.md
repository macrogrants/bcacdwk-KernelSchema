# PORTABLE · 内核配置如何取值（74）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-398f3a054fcab"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3093)

<a id="rule-89eb51d079460"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3093)

<a id="rule-99f568fa0c0e7"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3093)

<a id="rule-222e134cc41b6"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3093)

<a id="rule-02c46bbedd0ed"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3100)

<a id="rule-be10235ff2d28"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3093)

<a id="rule-b97589d144af4"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3093)

<a id="rule-b5874a41fbe9d"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3095)

<a id="rule-ca4a5774423b7"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3095)

<a id="rule-abe48f360bb67"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3095)

<a id="rule-a24c1e9f42e66"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3095)

<a id="rule-8d7c868df707a"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3102)

<a id="rule-8f29b1a4d8631"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3095)

<a id="rule-1c45815c37977"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3095)

<a id="rule-022b2e8ea03fb"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3380)

<a id="rule-baea65f851ad5"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3380)

<a id="rule-62c8bb89abae6"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3380)

<a id="rule-8e21fd6d0438f"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3380)

<a id="rule-17b031286f427"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3387)

<a id="rule-265a0f2c72fcd"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3380)

<a id="rule-ed6048d9fdfc4"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3380)

<a id="rule-c90984f588a6c"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3342)

<a id="rule-9eb633353810d"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3342)

<a id="rule-a7c832847c7c2"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3342)

<a id="rule-cd8e4177488b7"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3342)

<a id="rule-a1e3820731909"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3349)

<a id="rule-b350540de4daa"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3342)

<a id="rule-3c29ce375a21c"></a> `GenerateSM80_TensorOp_16864_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3342)

<a id="rule-cd35d6d79d3cf"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3361)

<a id="rule-75d367b544c85"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3361)

<a id="rule-3ca896ca48710"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3361)

<a id="rule-7456e460d3355"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3361)

<a id="rule-d7d1060f362b0"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3368)

<a id="rule-a1f33c5a7ef71"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3361)

<a id="rule-0068607831a67"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3361)

<a id="rule-11eb194fd3894"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3386)

<a id="rule-a0e25c2019f86"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3386)

<a id="rule-5d655a6294c6c"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3386)

<a id="rule-b5beb4b8dc921"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3386)

<a id="rule-5ccb53b1d2c99"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3393)

<a id="rule-da4b7fbf86283"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3386)

<a id="rule-bb5170a4d22ee"></a> `GenerateSM80_TensorOp_16864_Interleaved`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3386)

<a id="rule-9dddad9b07a1a"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3266)

<a id="rule-065dcef026f5c"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3266)

<a id="rule-be6ce6c031052"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3266)

<a id="rule-d418239020452"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3266)

<a id="rule-327e663d082ad"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3273)

<a id="rule-77e0afe315e1c"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3266)

<a id="rule-ea65c35a523c2"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3266)

<a id="rule-d0dd2f1fd0a98"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3213)

<a id="rule-8daf079c0bf0c"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3213)

<a id="rule-7b574350071cc"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3213)

<a id="rule-16ee47c4d61f6"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3213)

<a id="rule-e8bb1305fec7f"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3220)

<a id="rule-78953c92372d1"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3213)

<a id="rule-ae0fce52aeafb"></a> `GenerateSM80_TensorOp_16864_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3213)

<a id="rule-92b48a3ae8ccc"></a> `GenerateSM80_TensorOp_16864_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3232)

<a id="rule-0ece535c98fcd"></a> `GenerateSM80_TensorOp_16864_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3232)

<a id="rule-338a8507b2e0c"></a> `GenerateSM80_TensorOp_16864_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3232)

<a id="rule-abc6486b4512f"></a> `GenerateSM80_TensorOp_16864_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3232)

<a id="rule-f026e2e472413"></a> `GenerateSM80_TensorOp_16864_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3239)

<a id="rule-5ec168a109a3a"></a> `GenerateSM80_TensorOp_16864_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3232)

<a id="rule-e3d3dbc33b95c"></a> `GenerateSM80_TensorOp_16864_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3232)

<a id="rule-9e364b73d9776"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3275)

<a id="rule-4360fe81389ce"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3275)

<a id="rule-0893a63e6b0ea"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3275)

<a id="rule-1d0676f35c72b"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3275)

<a id="rule-8b125364db338"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3282)

<a id="rule-83fa02b4773b4"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3275)

<a id="rule-5c11f8210d11c"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3275)

<a id="rule-51eb8ac9f2ecc"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3277)

<a id="rule-f43e0900a9e4d"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3277)

<a id="rule-584293db1ac4e"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3277)

<a id="rule-1aaf3e0336aca"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3277)

<a id="rule-2403b16120823"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3284)

<a id="rule-526fafd3f3c33"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3277)

<a id="rule-ba5eebbee10ea"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3277)

<a id="rule-832ec1753d79d"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3279)

<a id="rule-3653d5fd60530"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3279)

<a id="rule-1f2cd02241878"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3279)

<a id="rule-d97dc5cb925c2"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3279)

<a id="rule-9da9781b42d10"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3286)

<a id="rule-663530bbc4e2d"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3279)

<a id="rule-2dc96c78ac8e0"></a> `GenerateSM80_TensorOp_16864_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3279)

<a id="rule-4226b56809889"></a> `GenerateSM80_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3516)

<a id="rule-602f1adac1526"></a> `GenerateSM80_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3516)

<a id="rule-9ee33e78c755b"></a> `GenerateSM80_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3516)

<a id="rule-4d50d4171ef6f"></a> `GenerateSM80_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3516)

<a id="rule-4445d6a50bd2c"></a> `GenerateSM80_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3523)

<a id="rule-9c97b76849506"></a> `GenerateSM80_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3516)

<a id="rule-0b645ea9fd8fc"></a> `GenerateSM80_TensorOp_1688`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3516)

<a id="rule-6ef4569bfe10d"></a> `GenerateSM80_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3471)

<a id="rule-949e270fa76c9"></a> `GenerateSM80_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3471)

<a id="rule-f639a9e264ff0"></a> `GenerateSM80_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3471)

<a id="rule-14bdd1e5ddd83"></a> `GenerateSM80_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3471)

<a id="rule-f7c908731bdeb"></a> `GenerateSM80_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3478)

<a id="rule-de13376ba912f"></a> `GenerateSM80_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3471)

<a id="rule-b07d6faee066d"></a> `GenerateSM80_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3471)

<a id="rule-cbebb180a22bd"></a> `GenerateSM80_TensorOp_1688_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3774)

<a id="rule-badcd8c453668"></a> `GenerateSM80_TensorOp_1688_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3774)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
