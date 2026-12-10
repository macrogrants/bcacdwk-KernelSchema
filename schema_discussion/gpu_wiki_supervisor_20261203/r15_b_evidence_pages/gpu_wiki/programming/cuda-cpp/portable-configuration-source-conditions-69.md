# PORTABLE · 内核配置如何取值（69）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e11cb9f48fab9"></a> `GenerateSM75_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1823)

<a id="rule-c2aceea7846d7"></a> `GenerateSM75_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1816)

<a id="rule-dd79acdb6cb61"></a> `GenerateSM75_TensorOp_1688`。对齐要求 `alignment_constraints` 取 `[8, 4, 2, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1816)

<a id="rule-ec02e75fd15a4"></a> `GenerateSM75_TensorOp_1688_FewChannels`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1769)

<a id="rule-c4f4e75f56bb0"></a> `GenerateSM75_TensorOp_1688_FewChannels`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1769)

<a id="rule-b6d99f2731c01"></a> `GenerateSM75_TensorOp_1688_FewChannels`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1769)

<a id="rule-a6de9aad3b404"></a> `GenerateSM75_TensorOp_1688_FewChannels`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1769)

<a id="rule-3d37ad0847bd5"></a> `GenerateSM75_TensorOp_1688_FewChannels`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1776)

<a id="rule-f31db1890feed"></a> `GenerateSM75_TensorOp_1688_FewChannels`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1769)

<a id="rule-f2cdbdc324045"></a> `GenerateSM75_TensorOp_1688_FewChannels`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1769)

<a id="rule-8ed07b280a85c"></a> `GenerateSM75_TensorOp_88128`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2242)

<a id="rule-69afe37ae8235"></a> `GenerateSM75_TensorOp_88128`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2242)

<a id="rule-99c81f46dbf85"></a> `GenerateSM75_TensorOp_88128`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2242)

<a id="rule-6c30a7dca2612"></a> `GenerateSM75_TensorOp_88128`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2242)

<a id="rule-611dc8f1a51b5"></a> `GenerateSM75_TensorOp_88128`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2249)

<a id="rule-0286fcdadb44b"></a> `GenerateSM75_TensorOp_88128`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2242)

<a id="rule-eebf7674af61b"></a> `GenerateSM75_TensorOp_88128`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2242)

<a id="rule-89401374970eb"></a> `GenerateSM75_TensorOp_88128`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2260)

<a id="rule-4b5af9c5113cf"></a> `GenerateSM75_TensorOp_88128`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2260)

<a id="rule-01858ef303c34"></a> `GenerateSM75_TensorOp_88128`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2260)

<a id="rule-69a9b07f41250"></a> `GenerateSM75_TensorOp_88128`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2260)

<a id="rule-ea9e5aa60bb18"></a> `GenerateSM75_TensorOp_88128`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2267)

<a id="rule-77db2c58da0ae"></a> `GenerateSM75_TensorOp_88128`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2260)

<a id="rule-94fed08bbe1de"></a> `GenerateSM75_TensorOp_88128`。对齐要求 `alignment_constraints` 取 `[128]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2260)

<a id="rule-4c30483560f2d"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2085)

<a id="rule-99ce41fa6b7d3"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2085)

<a id="rule-0d86d6bc79564"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2085)

<a id="rule-6566da9d4132b"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2085)

<a id="rule-3b195c438c62a"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2092)

<a id="rule-4d3b19b39ea3b"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2085)

<a id="rule-db5f1ab66feed"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNC32HW32, LayoutType.TensorC32RSK32, LayoutType.TensorNC32HW32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2085)

<a id="rule-ca490a9fef120"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2041)

<a id="rule-a61f7dc2b9a5f"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2041)

<a id="rule-302cc3a15da21"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2041)

<a id="rule-309a714540b61"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2041)

<a id="rule-a6441e894a0ee"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2048)

<a id="rule-70db2939bb725"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2041)

<a id="rule-24ffc74a52f98"></a> `GenerateSM75_TensorOp_8816_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved32, LayoutType.RowMajorInterleaved32, LayoutType.ColumnMajorInterleaved32)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2041)

<a id="rule-f640bb90e5bbc"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2061)

<a id="rule-158ccabf34a07"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2061)

<a id="rule-768336ac8ccfa"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2061)

<a id="rule-5bdc411f2db3d"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2061)

<a id="rule-5b7cff4899368"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2068)

<a id="rule-5150423eb678b"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2061)

<a id="rule-1324387b83bcd"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2061)

<a id="rule-3df5ea81f762d"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2091)

<a id="rule-a49d04fbe2409"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2091)

<a id="rule-28750895df2ce"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2091)

<a id="rule-f4a57c44921b9"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2091)

<a id="rule-3e7ceddf14435"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2098)

<a id="rule-652d578222f3f"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2091)

<a id="rule-f7b126151221b"></a> `GenerateSM75_TensorOp_8816_Interleaved`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2091)

<a id="rule-97e802f0d1a52"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1999)

<a id="rule-967e91b32644a"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1999)

<a id="rule-fc91c88444c70"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1999)

<a id="rule-14e780eb537d1"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1999)

<a id="rule-08d63969d932d"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2006)

<a id="rule-d4e039f5e686a"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1999)

<a id="rule-ad3844d9c4b1d"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1999)

<a id="rule-e2ce600fc2312"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1939)

<a id="rule-f98b2663d8393"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1939)

<a id="rule-0026c67ecf593"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1939)

<a id="rule-6c88238a229b0"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1939)

<a id="rule-873a50ab6346e"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1946)

<a id="rule-07a038c4aed4b"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1939)

<a id="rule-312fe899fae84"></a> `GenerateSM75_TensorOp_8816_TN`。坐标布局 `layouts` 取 `[(LayoutType.RowMajor, LayoutType.ColumnMajor, LayoutType.ColumnMajor)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1939)

<a id="rule-b4285e5c64c61"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1960)

<a id="rule-b2eb63bf3ef51"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1960)

<a id="rule-824fa41833b85"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1960)

<a id="rule-4fd337e4775ec"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1960)

<a id="rule-50c75ddfbc9a4"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1967)

<a id="rule-c1c9be13edc5f"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1960)

<a id="rule-bdfcbe9fd4dac"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints_small_channels` 取 `[16, 8, 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1960)

<a id="rule-3347c073b0834"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1959)

<a id="rule-cbde77c59bd02"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1959)

<a id="rule-c3ea6c54faf38"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1959)

<a id="rule-542d10a3b5dff"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1959)

<a id="rule-20b50a7fcd372"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1966)

<a id="rule-765b71bcba90d"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1959)

<a id="rule-9fce96995fc89"></a> `GenerateSM75_TensorOp_8816_TN`。对齐要求 `alignment_constraints` 取 `[16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1959)

<a id="rule-5ad1845d9579c"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2029)

<a id="rule-b8dc4a199e018"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2029)

<a id="rule-f54434c95f84f"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2029)

<a id="rule-9e4311150d77b"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2029)

<a id="rule-5e9d34bfe0949"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2036)

<a id="rule-9457db6d38bf2"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2029)

<a id="rule-ad3c88f33fcb3"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；op.tile_description.threadblock_shape[1] >= 128`。对齐要求 `op.C.alignment` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2029)

<a id="rule-e3c7ae80555bf"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2031)

<a id="rule-babaa71730a38"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2031)

<a id="rule-aad3ee009bc02"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2031)

<a id="rule-e7884b4b8ad7b"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2031)

<a id="rule-a63ac157631f7"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2038)

<a id="rule-b753e6b7a9df8"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2031)

<a id="rule-03b51f589f8d7"></a> `GenerateSM75_TensorOp_8816_TN`。分支 `math_inst.element_a != math_inst.element_accumulator；非（op.tile_description.threadblock_shape[1] >= 128）`。对齐要求 `op.C.alignment` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L2031)

<a id="rule-acf0bd95e4778"></a> `GenerateSM75_TensorOp_8832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L2182)

<a id="rule-3216238624ec5"></a> `GenerateSM75_TensorOp_8832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L2182)

<a id="rule-f7f27992651b9"></a> `GenerateSM75_TensorOp_8832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L2182)

<a id="rule-f15e7497207fc"></a> `GenerateSM75_TensorOp_8832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L2182)

<a id="rule-2355792a5dce4"></a> `GenerateSM75_TensorOp_8832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L2189)

<a id="rule-82417bdb35ac5"></a> `GenerateSM75_TensorOp_8832_Interleaved`。坐标布局 `layouts` 取 `[(LayoutType.ColumnMajorInterleaved64, LayoutType.RowMajorInterleaved64, LayoutType.ColumnMajorInterleaved64)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L2182)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
