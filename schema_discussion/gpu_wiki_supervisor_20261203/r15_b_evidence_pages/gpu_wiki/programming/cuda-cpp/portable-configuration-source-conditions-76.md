# PORTABLE · 内核配置如何取值（76）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5cae0ef9db84c"></a> `GenerateSM80_TensorOp_1688_trmm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3914)

<a id="rule-a99ba58679c93"></a> `GenerateSM80_TensorOp_1688_trmm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3907)

<a id="rule-fd08bc65f39a7"></a> `GenerateSM80_TensorOp_1688_trmm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3907)

<a id="rule-68d653f37280d"></a> `GenerateSM80_TensorOp_1688_trmm`。对齐要求 `alignment_constraints` 取 `[1, 2, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3940)

<a id="rule-5b3fbb5c9a36e"></a> `GenerateSM80_TensorOp_1688_trmm`。对齐要求 `alignment_constraints` 取 `[1, 2, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3940)

<a id="rule-12034e5ecb40a"></a> `GenerateSM80_TensorOp_1688_trmm`。对齐要求 `alignment_constraints` 取 `[1, 2, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3940)

<a id="rule-9f127ec4cb1a4"></a> `GenerateSM80_TensorOp_1688_trmm`。对齐要求 `alignment_constraints` 取 `[1, 2, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3940)

<a id="rule-dc34c5dce1edb"></a> `GenerateSM80_TensorOp_1688_trmm`。对齐要求 `alignment_constraints` 取 `[1, 2, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3947)

<a id="rule-cf6b0e7df06ac"></a> `GenerateSM80_TensorOp_1688_trmm`。对齐要求 `alignment_constraints` 取 `[1, 2, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3940)

<a id="rule-8873cc613f1d8"></a> `GenerateSM80_TensorOp_1688_trmm`。对齐要求 `alignment_constraints` 取 `[1, 2, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3940)

<a id="rule-87e6a2d3674a2"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L3974)

<a id="rule-f170e2f5ccade"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L3974)

<a id="rule-302c5bceeed1a"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L3974)

<a id="rule-3068eb2422b40"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L3974)

<a id="rule-d9f25b4503b6b"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L3981)

<a id="rule-081f9361c218b"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L3974)

<a id="rule-185d030e2d2ee"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L3974)

<a id="rule-e4fa6fcff7505"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4020)

<a id="rule-d5ae77d9a27b0"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4020)

<a id="rule-620d913713e89"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4020)

<a id="rule-b1b34824d57e3"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4020)

<a id="rule-4fbba7d2f968c"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4027)

<a id="rule-bd940a5ed023a"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4020)

<a id="rule-ccf3e5e99aea0"></a> `GenerateSM80_TensorOp_1688_trmm_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4020)

<a id="rule-eb94daf120906"></a> `GenerateSM80_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4176)

<a id="rule-976be940e9872"></a> `GenerateSM80_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4176)

<a id="rule-83bf1dd905dd2"></a> `GenerateSM80_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4176)

<a id="rule-47fd7f175374e"></a> `GenerateSM80_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4176)

<a id="rule-8576c87cf9e83"></a> `GenerateSM80_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4183)

<a id="rule-b42eccf323250"></a> `GenerateSM80_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4176)

<a id="rule-fa9f770bfad6e"></a> `GenerateSM80_TensorOp_884`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4176)

<a id="rule-fef81fc284614"></a> `GenerateSM80_TensorOp_884_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4223)

<a id="rule-53628c315595e"></a> `GenerateSM80_TensorOp_884_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4223)

<a id="rule-bb35909ec0dbc"></a> `GenerateSM80_TensorOp_884_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4223)

<a id="rule-c2658548e2106"></a> `GenerateSM80_TensorOp_884_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4223)

<a id="rule-d882a120ec506"></a> `GenerateSM80_TensorOp_884_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4230)

<a id="rule-033064f4536a0"></a> `GenerateSM80_TensorOp_884_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4223)

<a id="rule-85159eaba4696"></a> `GenerateSM80_TensorOp_884_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4223)

<a id="rule-a3e2f1101fe5a"></a> `GenerateSM80_TensorOp_884_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4279)

<a id="rule-e053baa699835"></a> `GenerateSM80_TensorOp_884_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4279)

<a id="rule-f165ff660a9a1"></a> `GenerateSM80_TensorOp_884_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4279)

<a id="rule-e5381cdb6d8c4"></a> `GenerateSM80_TensorOp_884_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4279)

<a id="rule-f109352640330"></a> `GenerateSM80_TensorOp_884_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4286)

<a id="rule-f571b3e6b5d0e"></a> `GenerateSM80_TensorOp_884_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4279)

<a id="rule-56915d658ff54"></a> `GenerateSM80_TensorOp_884_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4279)

<a id="rule-de722ec9aee1c"></a> `GenerateSM80_TensorOp_884_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4309)

<a id="rule-5a4f9c059e7c6"></a> `GenerateSM80_TensorOp_884_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4309)

<a id="rule-f85156d8300e4"></a> `GenerateSM80_TensorOp_884_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4309)

<a id="rule-2b2c6ddd80153"></a> `GenerateSM80_TensorOp_884_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4309)

<a id="rule-d0862dbd66e32"></a> `GenerateSM80_TensorOp_884_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4316)

<a id="rule-d4f41a419a9be"></a> `GenerateSM80_TensorOp_884_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4309)

<a id="rule-4d4b42220989a"></a> `GenerateSM80_TensorOp_884_rank_k`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4309)

<a id="rule-a55d13449fe3e"></a> `GenerateSM80_TensorOp_884_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4328)

<a id="rule-7a687d79335b7"></a> `GenerateSM80_TensorOp_884_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4328)

<a id="rule-6fc0cb633da01"></a> `GenerateSM80_TensorOp_884_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4328)

<a id="rule-91d026b8f7c56"></a> `GenerateSM80_TensorOp_884_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4328)

<a id="rule-b65427b8516b3"></a> `GenerateSM80_TensorOp_884_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4335)

<a id="rule-67d0606178f68"></a> `GenerateSM80_TensorOp_884_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4328)

<a id="rule-e6f02d130ea4c"></a> `GenerateSM80_TensorOp_884_rank_k`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4328)

<a id="rule-cfb1b17e59c7c"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4354)

<a id="rule-564c39add97ff"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4354)

<a id="rule-a1f5b44380214"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4354)

<a id="rule-da0874a32e6cc"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4354)

<a id="rule-925e4d3849d86"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4361)

<a id="rule-1aaf2790e38b5"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4354)

<a id="rule-d20d7934d5cf1"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4354)

<a id="rule-fceddc9ebc775"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4373)

<a id="rule-bec8b78f23313"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4373)

<a id="rule-bda9644a736aa"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4373)

<a id="rule-d3237c6991f8c"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4373)

<a id="rule-2e917e0fa8ac1"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4380)

<a id="rule-782d2c24ab8f0"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4373)

<a id="rule-37a52196b0cc3"></a> `GenerateSM80_TensorOp_884_rank_k_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4373)

<a id="rule-fd33e3afeff0f"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4404)

<a id="rule-1bb9888bd5fb6"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4404)

<a id="rule-b9910e653d01e"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4404)

<a id="rule-3156e5849c1dc"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4404)

<a id="rule-67fb7e0edd56f"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4411)

<a id="rule-782494f3ec1c1"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4404)

<a id="rule-77f001a48a202"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor), (LayoutType.RowMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4404)

<a id="rule-82e309c4f0219"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4423)

<a id="rule-fa8aba47d628c"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4423)

<a id="rule-550d28d06e804"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4423)

<a id="rule-f625e3b2b7480"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4423)

<a id="rule-91c5cfcfc16d7"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4430)

<a id="rule-cb52caf6d290a"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4423)

<a id="rule-c0e2dbd6b70be"></a> `GenerateSM80_TensorOp_884_rank_k_complex_gaussian`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4423)

<a id="rule-5a42437616a85"></a> `GenerateSM80_TensorOp_884_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4606)

<a id="rule-e889d9001ce4f"></a> `GenerateSM80_TensorOp_884_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4606)

<a id="rule-71b59a10c6448"></a> `GenerateSM80_TensorOp_884_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4606)

<a id="rule-548348246a203"></a> `GenerateSM80_TensorOp_884_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4606)

<a id="rule-0b06b28fd8b40"></a> `GenerateSM80_TensorOp_884_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4613)

<a id="rule-9101d8662fb13"></a> `GenerateSM80_TensorOp_884_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4606)

<a id="rule-c56595a22f53b"></a> `GenerateSM80_TensorOp_884_symm`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L4606)

<a id="rule-7cbac17004fa8"></a> `GenerateSM80_TensorOp_884_symm`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L4628)

<a id="rule-b2c7b47ccb452"></a> `GenerateSM80_TensorOp_884_symm`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L4628)

<a id="rule-ce129fbdd8004"></a> `GenerateSM80_TensorOp_884_symm`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L4628)

<a id="rule-2543db2d823b5"></a> `GenerateSM80_TensorOp_884_symm`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L4628)

<a id="rule-39ce1b72c3709"></a> `GenerateSM80_TensorOp_884_symm`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L4635)

<a id="rule-60c410c9facee"></a> `GenerateSM80_TensorOp_884_symm`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L4628)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
