# PORTABLE · 内核配置如何取值（73）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b3b35df8e23b1"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2869)

<a id="rule-c612fdb4ef7e8"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2869)

<a id="rule-7af26fd9f3092"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2868)

<a id="rule-67de92edb890e"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2868)

<a id="rule-91d36024427c4"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2868)

<a id="rule-1ba8b52e36de9"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2868)

<a id="rule-f101b5d86aaea"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2875)

<a id="rule-2d02eb90b9d7f"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2868)

<a id="rule-4bb37117b378a"></a> `GenerateSM80_TensorOp_16832_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2868)

<a id="rule-f231a9ef81693"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2926)

<a id="rule-d8a1298d004b7"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2926)

<a id="rule-03d59de6c087d"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2926)

<a id="rule-c597a5a4b398f"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2926)

<a id="rule-a1bb05bf93c8b"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2933)

<a id="rule-ef0edf64de5d6"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2926)

<a id="rule-457da0752902d"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2926)

<a id="rule-dcfb79199cee7"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2928)

<a id="rule-e2936becac18f"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2928)

<a id="rule-713a2b9183ecb"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2928)

<a id="rule-b1758a6d09c2a"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2928)

<a id="rule-3cae55f683ac1"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2935)

<a id="rule-eb91e0e3b16c8"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2928)

<a id="rule-fdc7e8db3fdb0"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2928)

<a id="rule-bc2a574d6653c"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2930)

<a id="rule-d0ad13c45cb74"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2930)

<a id="rule-cd6e02895d98b"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2930)

<a id="rule-23ce645899f00"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2930)

<a id="rule-4bf53a8eee804"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2937)

<a id="rule-31121c45e6213"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2930)

<a id="rule-0b291883503fd"></a> `GenerateSM80_TensorOp_16832_TN`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2930)

<a id="rule-a670f60d869eb"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2939)

<a id="rule-198aa30feca19"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2939)

<a id="rule-ff9869bff17dc"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2939)

<a id="rule-b897df10616d4"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2939)

<a id="rule-7db28d25e6d15"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2946)

<a id="rule-bdd741c28a22e"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2939)

<a id="rule-38048e7fefd7b"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2939)

<a id="rule-a862a0e190750"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[32, 16, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2958)

<a id="rule-6348403989cc9"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[32, 16, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2958)

<a id="rule-a5bb1beffec85"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[32, 16, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2958)

<a id="rule-a80da50155101"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[32, 16, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2958)

<a id="rule-a6ee282d2ae85"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[32, 16, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2965)

<a id="rule-2f908c27b1cad"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[32, 16, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2958)

<a id="rule-0af9c72b7f519"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。对齐要求 `alignment_constraints` 取 `[[32, 16, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2958)

<a id="rule-6306bde969d4d"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[32, 16, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2993)

<a id="rule-267ebb478be0c"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[32, 16, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2993)

<a id="rule-29f65e652d36f"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[32, 16, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2993)

<a id="rule-78a84f202e8f5"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[32, 16, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2993)

<a id="rule-16e4138a9efb9"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[32, 16, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3000)

<a id="rule-6e6283934adf4"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[32, 16, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2993)

<a id="rule-43cdb828f5f4d"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[32, 16, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2993)

<a id="rule-f8870a8db2263"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3008)

<a id="rule-4a2e31ac2939e"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3008)

<a id="rule-6b58ab58bb920"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3008)

<a id="rule-caa445c350d33"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3008)

<a id="rule-a6d4c38282330"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3015)

<a id="rule-96a374c23260b"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3008)

<a id="rule-b31eafd949fae"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3008)

<a id="rule-2e5f15ce7138c"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3010)

<a id="rule-0d27a5f064f53"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3010)

<a id="rule-6daf284e7efd7"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3010)

<a id="rule-ef66b0d283f52"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3010)

<a id="rule-d11afc86f6353"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3017)

<a id="rule-834c361d69d79"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3010)

<a id="rule-3470d5fa8fa0f"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `op.tile_description.threadblock_shape[1] >= 128；非（op.tile_description.threadblock_shape[0] == 32）`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3010)

<a id="rule-a6967962f7a59"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3012)

<a id="rule-7103c5492af11"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3012)

<a id="rule-47747e8dc61af"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3012)

<a id="rule-36c25773f6ef2"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3012)

<a id="rule-cf42558d7b701"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3019)

<a id="rule-d8c23875c3afa"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3012)

<a id="rule-a4081b5ed21f3"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_a`。分支 `非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3012)

<a id="rule-c0c42abaa1f56"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3021)

<a id="rule-688397420541e"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3021)

<a id="rule-1c1cb168f836e"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3021)

<a id="rule-8c65750d19814"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3021)

<a id="rule-2de53301539de"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3028)

<a id="rule-dfc38ab4ee036"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3021)

<a id="rule-12a63a4451039"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3021)

<a id="rule-2eacb501e76fb"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[16, 32, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3040)

<a id="rule-0bc34fb97f299"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[16, 32, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3040)

<a id="rule-7c16a54907408"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[16, 32, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3040)

<a id="rule-39c09ef403a13"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[16, 32, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3040)

<a id="rule-6fa35f81ef8f0"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[16, 32, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3047)

<a id="rule-a9efb06f3f7f5"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[16, 32, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3040)

<a id="rule-49efb11307800"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。对齐要求 `alignment_constraints` 取 `[[16, 32, 4]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3040)

<a id="rule-b572de15e3ad8"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[16, 32, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3076)

<a id="rule-f246ec1e70fa7"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[16, 32, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3076)

<a id="rule-73aec291598b2"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[16, 32, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3076)

<a id="rule-60b41b5cd80be"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[16, 32, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3076)

<a id="rule-305aa28922def"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[16, 32, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3083)

<a id="rule-3b62ad4e7c7f5"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[16, 32, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3076)

<a id="rule-06a925dbeaa13"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `math_inst.element_a != math_inst.element_accumulator`。对齐要求 `alignment_constraints` 取 `[[16, 32, 16]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3076)

<a id="rule-5f2487a4571d5"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3091)

<a id="rule-5f82f8a1ea0e4"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3091)

<a id="rule-37aa868f38825"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3091)

<a id="rule-524975e137edd"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3091)

<a id="rule-5df0aff393a05"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3098)

<a id="rule-7bfea0a4a0255"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3091)

<a id="rule-9f4491fd5642f"></a> `GenerateSM80_TensorOp_16832_TN_mixed_input_upcast_b`。分支 `op.tile_description.threadblock_shape[1] >= 128；op.tile_description.threadblock_shape[0] == 32`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3091)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
