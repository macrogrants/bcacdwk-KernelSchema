# PORTABLE · 内核配置如何取值（59）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-bd051c2c48e00"></a> `GenerateSM100_TensorOp_16b_UMMA_gemm_stream_k`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8766)

<a id="rule-f398ff6e9caa0"></a> `GenerateSM100_TensorOp_16b_UMMA_gemm_stream_k`。调度 `tile_schedulers` 取 `[TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8675)

<a id="rule-aaeb28d3bea01"></a> `GenerateSM100_TensorOp_16b_UMMA_gemm_stream_k`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8724)

<a id="rule-a14407af7062c"></a> `GenerateSM100_TensorOp_16b_UMMA_gemm_stream_k`。分支 `math_inst.element_a != math_inst.element_accumulator`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types_mixed[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8791)

<a id="rule-d3bc3a4ac086d"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8925)

<a id="rule-86ce91670f1be"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8877)

<a id="rule-a41e8f9183595"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8902)

<a id="rule-976ef9de25f4a"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8877)

<a id="rule-3aa61ef3e3b01"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。cluster 配置 `cluster_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8902)

<a id="rule-8853ec94f1414"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8932)

<a id="rule-7979133730a30"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8884)

<a id="rule-a7e04247d94f2"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8909)

<a id="rule-d6e55bf6b4605"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8884)

<a id="rule-a0e868d778895"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8909)

<a id="rule-b866487b94803"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8961)

<a id="rule-0b8e2465a082f"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8913)

<a id="rule-8c62e879a370f"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8938)

<a id="rule-110e13d2d7cd8"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8913)

<a id="rule-d4797abcef2a8"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8938)

<a id="rule-a42d9fcf2878a"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8913)

<a id="rule-91315518ced64"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8865)

<a id="rule-b5d8b0200c866"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8890)

<a id="rule-c270a7a26bf06"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8865)

<a id="rule-383797c54ba5d"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 8], [LayoutType.ColumnMajor, 8], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8890)

<a id="rule-183056081e980"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8927)

<a id="rule-84c8d1ba36a59"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8879)

<a id="rule-ab1104cdbec5e"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8904)

<a id="rule-9c17ab04ed508"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8879)

<a id="rule-19d7231a1a08c"></a> `GenerateSM100_TensorOp_16b_UMMA_moe_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8904)

<a id="rule-e403c657c1c67"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6718)

<a id="rule-624605f5c17d7"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6766)

<a id="rule-aeb43d8dbc567"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6825)

<a id="rule-730732c7bba30"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6841)

<a id="rule-364b401b01280"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6847)

<a id="rule-09d71cf32b257"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6863)

<a id="rule-91348ddddaa92"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6847)

<a id="rule-ed9a50f4a1213"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6863)

<a id="rule-1500fc14afbcb"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6847)

<a id="rule-2c8e4ab987b53"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6863)

<a id="rule-a9d02624045ec"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6728)

<a id="rule-fabe396392373"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6771)

<a id="rule-87ae5f8cea2c8"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6847)

<a id="rule-a28648eaa5131"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6863)

<a id="rule-383bba483f790"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6847)

<a id="rule-9a30624c3f19e"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6863)

<a id="rule-b3975e34cdc25"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L6819)

<a id="rule-6f3d9f1ce7f37"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L6841)

<a id="rule-611634b7915ca"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L6841)

<a id="rule-a51a665ebc84a"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L6841)

<a id="rule-263d1e4e20648"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L6841)

<a id="rule-e9a04bc3ef0fe"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L6841)

<a id="rule-615ff113c99b2"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L6722)

<a id="rule-f2ffb19b5002f"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10707)

<a id="rule-c353d6e47283f"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10684)

<a id="rule-001acf1301197"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10684)

<a id="rule-dfd1733fe407f"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10747)

<a id="rule-de6b37020a46c"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10724)

<a id="rule-d1dc50be9e086"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10724)

<a id="rule-867ad4d8a8262"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10722)

<a id="rule-4ca4c5924fd62"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10757)

<a id="rule-784db3303a0bd"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10699)

<a id="rule-b9ec5c12c528d"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10734)

<a id="rule-447282b84a54f"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10699)

<a id="rule-6ddb63520627b"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10734)

<a id="rule-91b7d9fe163cc"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10716)

<a id="rule-45d9957429748"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10693)

<a id="rule-526cb0917beb9"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10693)

<a id="rule-444decdebf962"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10712)

<a id="rule-64d1c4550a9bc"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10689)

<a id="rule-c69769876b139"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10689)

<a id="rule-42bf45c1a5df6"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10752)

<a id="rule-c6ae479c9c634"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10729)

<a id="rule-423a718cc5177"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_complex`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10729)

<a id="rule-6e6f8c3a8ac59"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_stream_k`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8590)

<a id="rule-21f525ed73d7e"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_stream_k`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8624)

<a id="rule-143514392a54b"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8601)

<a id="rule-cc0a4c9a73dd0"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8630)

<a id="rule-020b77734f824"></a> `GenerateSM100_TensorOp_32b_UMMA_gemm_stream_k`。调度 `tile_schedulers` 取 `[TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L8595)

<a id="rule-be0bfa083f869"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10818)

<a id="rule-eca7fa0055996"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10795)

<a id="rule-73416e80c1e35"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10795)

<a id="rule-279bc399430b8"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10853)

<a id="rule-32525367270eb"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10830)

<a id="rule-7d121ee158af7"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10830)

<a id="rule-ab59b28207314"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10829)

<a id="rule-97086d80ebd10"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10859)

<a id="rule-b8b6fe9dd20ed"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10806)

<a id="rule-a75a87661ba97"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10836)

<a id="rule-49249ec9e4574"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10806)

<a id="rule-97cba269294e5"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10836)

<a id="rule-707b65b133224"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10823)

<a id="rule-41d7bfea7a083"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10800)

<a id="rule-6018fa9d8430f"></a> `GenerateSM100_TensorOp_FastF32_UMMA_gemm_complex_stream_k`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10800)

<a id="rule-f114255a8c8ef"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9192)

<a id="rule-7a569689c9e7a"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9144)

<a id="rule-20adfcfe924db"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9169)

<a id="rule-b827668afe9a8"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9144)

<a id="rule-fcc5bf10527e5"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9169)

<a id="rule-4664629a4a267"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9212)

<a id="rule-03834fadf42d0"></a> `GenerateSM100_TensorOp_fp4_UMMA_MoE_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9164)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
