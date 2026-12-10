# PORTABLE · 内核配置如何取值（67）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a1067af3c84b1"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11925)

<a id="rule-5defa7ead56ad"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11631)

<a id="rule-e0ded9e56a9df"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11892)

<a id="rule-061d1d87d2b78"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11631)

<a id="rule-ba5556493bbba"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11902)

<a id="rule-8877e767328a4"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `pingpong_tile_sizes` 取 `[[64, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10256)

<a id="rule-fefed98e8682d"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `pingpong_tile_sizes` 取 `[[64, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11894)

<a id="rule-04cf35f2b5cdc"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `pingpong_tile_sizes` 取 `[[64, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11600)

<a id="rule-3d5b07d1ead34"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `pingpong_tile_sizes` 取 `[[64, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11861)

<a id="rule-1a856e09dbfd2"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `pingpong_tile_sizes` 取 `[[64, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11600)

<a id="rule-72951bf92f3ae"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。尺寸 `pingpong_tile_sizes` 取 `[[64, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11871)

<a id="rule-983da4dccfb17"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `kernel_schedulers` 取 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperativeSm120, KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10297)

<a id="rule-11ce3865b6518"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `kernel_schedulers` 取 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperativeSm120, KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11935)

<a id="rule-ff52f069c230b"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `kernel_schedulers` 取 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperativeSm120, KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11641)

<a id="rule-f4d89f8c09ea5"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `kernel_schedulers` 取 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperativeSm120, KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11902)

<a id="rule-58086f627de46"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `kernel_schedulers` 取 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperativeSm120, KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11641)

<a id="rule-fa1a83158f6c3"></a> `GenerateSM120_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `kernel_schedulers` 取 `[KernelScheduleType.BlockwiseTmaWarpSpecializedCooperativeSm120, KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11912)

<a id="rule-50b268e077644"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9847)

<a id="rule-57b3b9ee65277"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11223)

<a id="rule-72f705c268de9"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10945)

<a id="rule-835d8894e311b"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11198)

<a id="rule-a96ef1fea0253"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10945)

<a id="rule-e5f09e9531b17"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shape` 取 `[1, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11200)

<a id="rule-da817a881b158"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9899)

<a id="rule-52860d130e8c8"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11276)

<a id="rule-e7a9708688c1b"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10997)

<a id="rule-505a952928612"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11251)

<a id="rule-796b513408490"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10997)

<a id="rule-b9a6af7de4144"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11253)

<a id="rule-2dd449b4bd0f0"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9949)

<a id="rule-51568391bbb0d"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11326)

<a id="rule-37e19a7e042a0"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11047)

<a id="rule-8d8df93e50ffe"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11301)

<a id="rule-571519a4a6544"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11047)

<a id="rule-cde5652544db3"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11303)

<a id="rule-39bba87100535"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9835)

<a id="rule-41f1a4b2d1520"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11209)

<a id="rule-1e697c8df3a0b"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10933)

<a id="rule-0df01ae207d76"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11186)

<a id="rule-184b7766748e4"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10933)

<a id="rule-8ea7d8efd01d1"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 128], [LayoutType.ColumnMajor, 128], [LayoutType.RowMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11186)

<a id="rule-3660a03dc7a60"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9839)

<a id="rule-59bc1a25b83ae"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11213)

<a id="rule-cdeb7b81a31b4"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10937)

<a id="rule-d7e3ae687f090"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11190)

<a id="rule-8a1fb3cbae301"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10937)

<a id="rule-bac3927c170c7"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes` 取 `[[16, 8, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11190)

<a id="rule-bbf6422a358f8"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9843)

<a id="rule-32bf1fae1d8a6"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10941)

<a id="rule-d47c742e10d25"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11194)

<a id="rule-8fc433ec9d12c"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10941)

<a id="rule-2c8f385511fe0"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 32, 128], [128, 64, 128], [128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11217)

<a id="rule-08762759001e2"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `tile_sizes` 取 `[[128, 32, 128], [128, 64, 128], [128, 128, 128]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11194)

<a id="rule-8eb9b27b4b44a"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.Mxf8f6f4TmaWarpSpecializedCooperativeSm120, KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9883)

<a id="rule-e1fdd548a21a1"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.Mxf8f6f4TmaWarpSpecializedCooperativeSm120, KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10981)

<a id="rule-6218db74344a1"></a> `GenerateSM120_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。调度 `kernel_schedules` 取 `[KernelScheduleType.Mxf8f6f4TmaWarpSpecializedCooperativeSm120, KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10981)

<a id="rule-3314b2b5b93e9"></a> `GenerateSM50_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1268)

<a id="rule-0254cc45d98a6"></a> `GenerateSM50_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1268)

<a id="rule-1be8181e41cbb"></a> `GenerateSM50_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1268)

<a id="rule-beef2a9518b2c"></a> `GenerateSM50_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1268)

<a id="rule-7f50481e2a267"></a> `GenerateSM50_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1275)

<a id="rule-177c12e3a09bb"></a> `GenerateSM50_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1268)

<a id="rule-1b99a95fab153"></a> `GenerateSM50_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1268)

<a id="rule-d8a63667265e7"></a> `GenerateSM50_Simt`。分支 `math_inst.element_a == DataType.f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1291)

<a id="rule-06a49bc8c0d8a"></a> `GenerateSM50_Simt`。分支 `math_inst.element_a == DataType.f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1291)

<a id="rule-14a1350f53694"></a> `GenerateSM50_Simt`。分支 `math_inst.element_a == DataType.f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1291)

<a id="rule-09fa3d2a8b9d0"></a> `GenerateSM50_Simt`。分支 `math_inst.element_a == DataType.f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1291)

<a id="rule-ace8f03bbf408"></a> `GenerateSM50_Simt`。分支 `math_inst.element_a == DataType.f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1298)

<a id="rule-d6b50a5ec318f"></a> `GenerateSM50_Simt`。分支 `math_inst.element_a == DataType.f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1291)

<a id="rule-5cda34672f981"></a> `GenerateSM50_Simt`。分支 `math_inst.element_a == DataType.f32`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1291)

<a id="rule-dce848f16eaf9"></a> `GenerateSM50_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1338)

<a id="rule-dcb9afeb78cd4"></a> `GenerateSM50_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1338)

<a id="rule-a51a3408e63ee"></a> `GenerateSM50_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1338)

<a id="rule-4d076abc77ab1"></a> `GenerateSM50_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1338)

<a id="rule-8598b3bf774fe"></a> `GenerateSM50_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1345)

<a id="rule-0e1c9e2f062cb"></a> `GenerateSM50_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1338)

<a id="rule-54eca3ebf0d61"></a> `GenerateSM50_Simt_complex`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1338)

<a id="rule-4fc88249db033"></a> `GenerateSM50_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1315)

<a id="rule-950bc6b6648fc"></a> `GenerateSM50_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1315)

<a id="rule-bb771267aa8b7"></a> `GenerateSM50_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1315)

<a id="rule-e4294e7893f7b"></a> `GenerateSM50_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1315)

<a id="rule-13783ad2c01c9"></a> `GenerateSM50_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1322)

<a id="rule-7c2cbfc8c7708"></a> `GenerateSM50_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1315)

<a id="rule-e119495d43942"></a> `GenerateSM50_Simt_complex`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1315)

<a id="rule-2a81ea7a939f2"></a> `GenerateSM60_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1370)

<a id="rule-f49fe5e97fa7c"></a> `GenerateSM60_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1370)

<a id="rule-60f612d794828"></a> `GenerateSM60_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1370)

<a id="rule-97f33aa577bbc"></a> `GenerateSM60_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1370)

<a id="rule-111bc7bdd3720"></a> `GenerateSM60_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1377)

<a id="rule-e831f3d6acc92"></a> `GenerateSM60_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1370)

<a id="rule-106db8e72c5b3"></a> `GenerateSM60_Simt`。对齐要求 `alignment_constraints` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1370)

<a id="rule-fe4a2d734a6d8"></a> `GenerateSM60_Simt_DepthwiseConv2d`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1429)

<a id="rule-160d8becbcfbc"></a> `GenerateSM60_Simt_DepthwiseConv2d`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1429)

<a id="rule-29d3c4999dcc2"></a> `GenerateSM60_Simt_DepthwiseConv2d`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L1429)

<a id="rule-1257e512de6c2"></a> `GenerateSM60_Simt_DepthwiseConv2d`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L1429)

<a id="rule-bbd7bacd3b782"></a> `GenerateSM60_Simt_DepthwiseConv2d`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L1436)

<a id="rule-405b3523de24c"></a> `GenerateSM60_Simt_DepthwiseConv2d`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L1429)

<a id="rule-8481a93abfb96"></a> `GenerateSM60_Simt_DepthwiseConv2d`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L1429)

<a id="rule-419ef866d68c6"></a> `GenerateSM60_Simt_DepthwiseConv2d`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L1463)

<a id="rule-b53081cf3c053"></a> `GenerateSM60_Simt_DepthwiseConv2d`。坐标布局 `conv_layout` 取 `(LayoutType.TensorNHWC, LayoutType.TensorNHWC, LayoutType.TensorNHWC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L1463)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
