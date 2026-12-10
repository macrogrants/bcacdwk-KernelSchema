# PORTABLE · 内核配置如何取值（62）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b1f9e92b879ff"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7178)

<a id="rule-5f6e318b5bf11"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_stream_k`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8822)

<a id="rule-1f47609f965a2"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_stream_k`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8874)

<a id="rule-24d5c8735f389"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8833)

<a id="rule-8c9ef6b02c80a"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8880)

<a id="rule-9a3401b493e67"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_stream_k`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8855)

<a id="rule-ea0bd37140cfb"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_stream_k`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8902)

<a id="rule-64dfd888afed4"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_stream_k`。调度 `tile_schedulers` 取 `[TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8827)

<a id="rule-32776a08007b3"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7372)

<a id="rule-817cc5499bb7c"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7698)

<a id="rule-9aa597f050e13"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7650)

<a id="rule-5437d22cff15e"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7675)

<a id="rule-ced06bfe8ca3a"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7650)

<a id="rule-818cb5efd3490"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7675)

<a id="rule-993d45036b01e"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7453)

<a id="rule-368bf9afe6d5c"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7779)

<a id="rule-87bcb17e2c78c"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7731)

<a id="rule-744850a6525df"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7756)

<a id="rule-0aa1d87183240"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7731)

<a id="rule-252d294642b4f"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7756)

<a id="rule-0635ce9a3ab56"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7366)

<a id="rule-259fc639832c1"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7692)

<a id="rule-e385b5d7a5a9e"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7644)

<a id="rule-ea720d29f074a"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7669)

<a id="rule-3d86cdcabc580"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7644)

<a id="rule-36374bb11cd25"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm_with_blockwise`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7669)

<a id="rule-46d51c143026b"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8987)

<a id="rule-0db21584f6903"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8939)

<a id="rule-004dc184718e2"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8964)

<a id="rule-8baf93cb58cab"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8939)

<a id="rule-66a2fbb52eac2"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8964)

<a id="rule-166ca9f9aa03d"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8994)

<a id="rule-3c144c68359d6"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8946)

<a id="rule-a05237f072934"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8971)

<a id="rule-b375138c6d16e"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8946)

<a id="rule-ca122793d4bc6"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8971)

<a id="rule-2ebf9e16f6d09"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9047)

<a id="rule-18073f9074f4c"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8999)

<a id="rule-46cb5fcb669cc"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9024)

<a id="rule-2b9ce4553a9f3"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8999)

<a id="rule-87f91f6a576f9"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9024)

<a id="rule-a86ea86bd1075"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8975)

<a id="rule-e9182c9c0edc3"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8927)

<a id="rule-ea352e339afe8"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8952)

<a id="rule-345a9bb9dda10"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8927)

<a id="rule-afb88a610b430"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 16], [LayoutType.ColumnMajor, 16], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8952)

<a id="rule-d699d88d73bdd"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8989)

<a id="rule-5b1af78a06dc2"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8941)

<a id="rule-54c20b76f228a"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8966)

<a id="rule-bf61f38b01ca4"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8941)

<a id="rule-1fe9a71593161"></a> `GenerateSM100_TensorOp_fp8_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8966)

<a id="rule-9b67f597eb64c"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8605)

<a id="rule-3de72d080097d"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9743)

<a id="rule-c51e4dcf57f97"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9695)

<a id="rule-7155f9efd0831"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9720)

<a id="rule-3a91cf244ef84"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8375)

<a id="rule-76b75d6677e2b"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9695)

<a id="rule-3d400648bc53e"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9720)

<a id="rule-fa228e4f700dd"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8709)

<a id="rule-40825f76f8e02"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9847)

<a id="rule-eb0e4104cc127"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9799)

<a id="rule-411f8633ee3f0"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9824)

<a id="rule-500579eb546c4"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8474)

<a id="rule-5ba3e17c8d4a5"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9799)

<a id="rule-0fbeaa6773de4"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9824)

<a id="rule-5e6cfde433b7f"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8620)

<a id="rule-a65db36252c2f"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8719)

<a id="rule-9294086656ef6"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9758)

<a id="rule-47d7619d85d7a"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9857)

<a id="rule-f61e5bdb82a90"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9710)

<a id="rule-988dfff73b0cc"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9809)

<a id="rule-34d2acd004734"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9735)

<a id="rule-1461b296f6a94"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9834)

<a id="rule-e95bd61273b09"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8385)

<a id="rule-853a7ef90fcc8"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8479)

<a id="rule-975041f75499b"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9710)

<a id="rule-3fd283702247c"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9809)

<a id="rule-52acde6383ffc"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9735)

<a id="rule-6f9012717ab77"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9834)

<a id="rule-031caac894b67"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8650)

<a id="rule-391657cb1bd0c"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8749)

<a id="rule-9f13031c32a83"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9788)

<a id="rule-a8ffeecab1812"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9887)

<a id="rule-ff73784c97f17"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9740)

<a id="rule-97ba937cd6fce"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9839)

<a id="rule-fc781432afb2c"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9765)

<a id="rule-b75c9b978b3bd"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9864)

<a id="rule-e02c02dc852c8"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8415)

<a id="rule-425b4c7477c33"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8509)

<a id="rule-3a4de85b5c691"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9740)

<a id="rule-bf3ad521a29e7"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9839)

<a id="rule-4aaae7fecac4d"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9765)

<a id="rule-48f5dc917ee5f"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9864)

<a id="rule-ff728a11d4b9e"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8614)

<a id="rule-240a34173b06c"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9752)

<a id="rule-e0ae0e0a112d6"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9704)

<a id="rule-54e6ece962f71"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9729)

<a id="rule-483d4a329f2d7"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9704)

<a id="rule-406655d0bf4d4"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9729)

<a id="rule-acad5ecda67ad"></a> `GenerateSM100_TensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8379)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
