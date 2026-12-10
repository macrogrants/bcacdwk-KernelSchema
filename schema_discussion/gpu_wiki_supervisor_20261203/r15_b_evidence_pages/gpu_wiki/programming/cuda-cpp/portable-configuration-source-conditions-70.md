# PORTABLE · 内核配置如何取值（70）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fc9cf307d1df5"></a> `GenerateSM75_TensorOp_8832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2182)

<a id="rule-c82b3c9b5c04b"></a> `GenerateSM75_TensorOp_8832_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2202)

<a id="rule-ffb542ccbdf0e"></a> `GenerateSM75_TensorOp_8832_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2202)

<a id="rule-c8126dbfc08b5"></a> `GenerateSM75_TensorOp_8832_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2202)

<a id="rule-783da5d6b13da"></a> `GenerateSM75_TensorOp_8832_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2202)

<a id="rule-760caded226d4"></a> `GenerateSM75_TensorOp_8832_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2209)

<a id="rule-f55e8b17d7205"></a> `GenerateSM75_TensorOp_8832_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2202)

<a id="rule-f5509b7b99df3"></a> `GenerateSM75_TensorOp_8832_Interleaved`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2202)

<a id="rule-86a915b212731"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2227)

<a id="rule-55dd614d41921"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2227)

<a id="rule-00be5cb128ce0"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2227)

<a id="rule-83f3dc60ceecd"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2227)

<a id="rule-b88ce062c3fb3"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2234)

<a id="rule-32fe609519059"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2227)

<a id="rule-1115ed2531bd0"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC64HW64, LayoutType.TensorC64RSK64, LayoutType.TensorNC64HW64)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2227)

<a id="rule-349cda940473b"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2233)

<a id="rule-a5dfb7eba2754"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2233)

<a id="rule-f85df4f6c1d0c"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2233)

<a id="rule-bcef8c91eb8d5"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2233)

<a id="rule-f4937c0a4803d"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2240)

<a id="rule-09123ff6b3810"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2233)

<a id="rule-f0b54cedc539c"></a> `GenerateSM75_TensorOp_8832_Interleaved`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2233)

<a id="rule-23e88b5051604"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2144)

<a id="rule-e31a998563226"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2144)

<a id="rule-d482dcd30ad59"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2144)

<a id="rule-ea08119f59a0f"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2144)

<a id="rule-4c6889df0a0aa"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2151)

<a id="rule-2fa6a63429357"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2144)

<a id="rule-fbe151d995fa0"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2144)

<a id="rule-c9875ba5a865b"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2100)

<a id="rule-78d99bfe25fa6"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2100)

<a id="rule-8b41a9b869a1c"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2100)

<a id="rule-18e1d466085f3"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2100)

<a id="rule-7131121419c78"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2107)

<a id="rule-a37d71f9ae317"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2100)

<a id="rule-3fbd35dfe685b"></a> `GenerateSM75_TensorOp_8832_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2100)

<a id="rule-2bbb321ec0264"></a> `GenerateSM75_TensorOp_8832_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2120)

<a id="rule-4a119af1e7fd7"></a> `GenerateSM75_TensorOp_8832_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2120)

<a id="rule-b79d12508bc3e"></a> `GenerateSM75_TensorOp_8832_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2120)

<a id="rule-d68e92d2b51f3"></a> `GenerateSM75_TensorOp_8832_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2120)

<a id="rule-42f3f2c0b51bc"></a> `GenerateSM75_TensorOp_8832_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2127)

<a id="rule-c516326818de9"></a> `GenerateSM75_TensorOp_8832_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2120)

<a id="rule-06f49fe0543bf"></a> `GenerateSM75_TensorOp_8832_TN`。对齐要求 `alignment_constraints` 取 `[32]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2120)

<a id="rule-c08a955a5dd35"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2168)

<a id="rule-35a9c3f259d6e"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2168)

<a id="rule-2d86be58a4802"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2168)

<a id="rule-d4a83123599d0"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2168)

<a id="rule-259dd1421f42f"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2175)

<a id="rule-3696c2bc95717"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2168)

<a id="rule-85185242bc31f"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2168)

<a id="rule-8a85d5329892c"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2170)

<a id="rule-e9467715683f2"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2170)

<a id="rule-5f2c505c7a0c3"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2170)

<a id="rule-d211cbec68ef3"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2170)

<a id="rule-c38abae2cfb47"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2177)

<a id="rule-dce1789711fda"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2170)

<a id="rule-bfbaaad8eca89"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；op.tile_description.threadblock_shape[1] == 64`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2170)

<a id="rule-2167ca60b48fd"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2172)

<a id="rule-d2ca9306d5716"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2172)

<a id="rule-42f558e548070"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2172)

<a id="rule-d8bb7e4efb0db"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2172)

<a id="rule-06b3856611241"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2179)

<a id="rule-286f7c9e4738a"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2172)

<a id="rule-6104e12fe7b57"></a> `GenerateSM75_TensorOp_8832_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）；非（op.tile_description.threadblock_shape[1] == 64）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2172)

<a id="rule-c595f3b352883"></a> `GenerateSM75_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2305)

<a id="rule-65547c63b354b"></a> `GenerateSM75_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2305)

<a id="rule-eb61435a29c65"></a> `GenerateSM75_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2305)

<a id="rule-db0ca3e2862fb"></a> `GenerateSM75_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2305)

<a id="rule-fc56269432105"></a> `GenerateSM75_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2312)

<a id="rule-e8152f7076758"></a> `GenerateSM75_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2305)

<a id="rule-5eef20e70a087"></a> `GenerateSM75_WmmaTensorOp_161616`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2305)

<a id="rule-c8ca570672930"></a> `GenerateSM80_PlanarComplexTensorOp_16816`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2607)

<a id="rule-e95ea1aa890e6"></a> `GenerateSM80_PlanarComplexTensorOp_16816`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2607)

<a id="rule-9ad5d1d18c6dc"></a> `GenerateSM80_PlanarComplexTensorOp_16816`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2607)

<a id="rule-20551e8377ee6"></a> `GenerateSM80_PlanarComplexTensorOp_16816`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2607)

<a id="rule-2faf708a814a5"></a> `GenerateSM80_PlanarComplexTensorOp_16816`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2614)

<a id="rule-67a620d57410b"></a> `GenerateSM80_PlanarComplexTensorOp_16816`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2607)

<a id="rule-cbf80cd61dd13"></a> `GenerateSM80_PlanarComplexTensorOp_16816`。对齐要求 `alignment_constraints` 取 `[8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2607)

<a id="rule-c9e27773889c1"></a> `GenerateSM80_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4902)

<a id="rule-37b60dacb606e"></a> `GenerateSM80_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4902)

<a id="rule-407eb221b8b21"></a> `GenerateSM80_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4902)

<a id="rule-daaa3cb85aa58"></a> `GenerateSM80_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4902)

<a id="rule-aef3676c1c776"></a> `GenerateSM80_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4909)

<a id="rule-9db155c73baf1"></a> `GenerateSM80_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4902)

<a id="rule-5c6e128869860"></a> `GenerateSM80_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4902)

<a id="rule-537448fc8e10e"></a> `GenerateSM80_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4864)

<a id="rule-cf9e512c431f1"></a> `GenerateSM80_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4864)

<a id="rule-90852f87ba460"></a> `GenerateSM80_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4864)

<a id="rule-1caf5c7fa56e9"></a> `GenerateSM80_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4864)

<a id="rule-2095d41da5ec0"></a> `GenerateSM80_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4871)

<a id="rule-f80c1b1eb01e7"></a> `GenerateSM80_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4864)

<a id="rule-45ce15c8b8a5d"></a> `GenerateSM80_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4864)

<a id="rule-ef126186f7001"></a> `GenerateSM80_Simt_f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4801)

<a id="rule-4d618ed161e26"></a> `GenerateSM80_Simt_f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4801)

<a id="rule-8b4d63fbd807d"></a> `GenerateSM80_Simt_f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4801)

<a id="rule-8bfd6bbe45d5b"></a> `GenerateSM80_Simt_f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4801)

<a id="rule-df1d4f883844f"></a> `GenerateSM80_Simt_f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4808)

<a id="rule-d0439a53c7a8b"></a> `GenerateSM80_Simt_f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4801)

<a id="rule-2f687a526b846"></a> `GenerateSM80_Simt_f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4801)

<a id="rule-a24b1f1bcfe48"></a> `GenerateSM80_Simt_f32`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4774)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
