# PORTABLE · 内核配置如何取值（64）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b5b326c9648f6"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7985)

<a id="rule-2f742dd978aaa"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8058)

<a id="rule-2883e630420bb"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8010)

<a id="rule-9fea5f1b13e6a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8083)

<a id="rule-b3d482946bfde"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7769)

<a id="rule-cdc233b171fe9"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8097)

<a id="rule-e6554b874d654"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8049)

<a id="rule-db5e9e5c9a9d8"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8074)

<a id="rule-bf09bf3933668"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7887)

<a id="rule-dcca9c7cb0e2f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8049)

<a id="rule-284941f18a3ac"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8074)

<a id="rule-04bec14b432e7"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 32], [128, 256, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7750)

<a id="rule-43803ccd05cfd"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_2sm` 取 `[[256, 128, 32], [256, 256, 32]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7754)

<a id="rule-5d5af51462312"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7660)

<a id="rule-697ab468602c4"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7987)

<a id="rule-e52be36577d6d"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7939)

<a id="rule-c7b54a7be8a84"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7964)

<a id="rule-fadfcefdd186a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7939)

<a id="rule-7cde5d59b08f9"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7964)

<a id="rule-a543d32118b9e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7661)

<a id="rule-3509db4542914"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7988)

<a id="rule-ac72c770e5f45"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7940)

<a id="rule-dd96329a9e68f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7965)

<a id="rule-c17a849fe6ed6"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7940)

<a id="rule-03548cc5e1b9c"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_1sm[1, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7965)

<a id="rule-58cf9e384a0cd"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7662)

<a id="rule-f39715444b29b"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7989)

<a id="rule-2a8042508d0b6"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7941)

<a id="rule-7f67995e292ee"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7966)

<a id="rule-f5bc6a18b6ade"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7941)

<a id="rule-74124a6c46f82"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7966)

<a id="rule-bbe7b5b9baf7c"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7663)

<a id="rule-c85d5fda13c50"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7990)

<a id="rule-e60c1dd01288d"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7942)

<a id="rule-75454810369ae"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7967)

<a id="rule-fa517eee43dea"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7942)

<a id="rule-d0fdb8c0f2fb0"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[2, 4, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7967)

<a id="rule-95bf8d79e1b03"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7664)

<a id="rule-fd5ad1bd2aa23"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7991)

<a id="rule-f1dbe32c97c0e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7943)

<a id="rule-78b5d5e1bb8ba"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7968)

<a id="rule-f07399a3ee0c4"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7943)

<a id="rule-7504ec1f5bb7e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_gemm_with_block_scaled.change_priority_func`。几何形状 `shapes_2sm[4, 2, 1]` 取 `6`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7968)

<a id="rule-42b67674a754e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9074)

<a id="rule-34f45a6280b42"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9026)

<a id="rule-910179c717d98"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9051)

<a id="rule-e9fd7ec693b16"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9026)

<a id="rule-7105a2f0c995e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9051)

<a id="rule-9114169db6892"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9102)

<a id="rule-3ea7cfa0940f2"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9054)

<a id="rule-74b45690f837b"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9079)

<a id="rule-b0754aee63692"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9054)

<a id="rule-b892551eb3314"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9079)

<a id="rule-63b78b30ff133"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[0][1]` 取 `128 // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9160)

<a id="rule-9215bd5bff87b"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[0][1]` 取 `128 // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9112)

<a id="rule-598b975cef011"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[0][1]` 取 `128 // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9137)

<a id="rule-a64a0488d8a8f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[0][1]` 取 `128 // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9112)

<a id="rule-4eeb5b8ee6948"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[0][1]` 取 `128 // DataTypeSize[data_type['a_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9137)

<a id="rule-b8e5778af6bcd"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[1][1]` 取 `128 // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9161)

<a id="rule-12518c589620f"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[1][1]` 取 `128 // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9113)

<a id="rule-921d691fbaf1e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[1][1]` 取 `128 // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9138)

<a id="rule-5ad3918feb807"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[1][1]` 取 `128 // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9113)

<a id="rule-a2f637d264b5a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[1][1]` 取 `128 // DataTypeSize[data_type['b_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9138)

<a id="rule-60ca6b0fe76b1"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9162)

<a id="rule-215993a8853bd"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9114)

<a id="rule-a6bc2392ffc92"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9139)

<a id="rule-7b32bb2e0c7f5"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9114)

<a id="rule-d26d87930ed86"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_type['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9139)

<a id="rule-66e2aa09e5a35"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 0], [LayoutType.ColumnMajor, 0], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9067)

<a id="rule-5318549389715"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 0], [LayoutType.ColumnMajor, 0], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9019)

<a id="rule-dfa9afd18103a"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 0], [LayoutType.ColumnMajor, 0], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9044)

<a id="rule-07ca18b5a37e8"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 0], [LayoutType.ColumnMajor, 0], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9019)

<a id="rule-fd8972935134e"></a> `GenerateSM100_TensorOp_mixed_8bits_UMMA_moe_gemm_with_block_scaled`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, 0], [LayoutType.ColumnMajor, 0], [LayoutType.ColumnMajor, 0]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9044)

<a id="rule-cd19329b3295e"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8270)

<a id="rule-e07194285c995"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9408)

<a id="rule-9f1c8b7a970fb"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9360)

<a id="rule-39e8956a36814"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9385)

<a id="rule-fddd920cac92c"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9360)

<a id="rule-50a264d5de84d"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [2, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9385)

<a id="rule-f823d5696259e"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8417)

<a id="rule-1c7cec8ba9b8f"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9555)

<a id="rule-1e34a48869af2"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9507)

<a id="rule-65cdef6cec489"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9532)

<a id="rule-135ff8a004367"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9507)

<a id="rule-e12455423d7ba"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [4, 1, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9532)

<a id="rule-6d80f2b79c8b4"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8281)

<a id="rule-2369ef2a28cfe"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8428)

<a id="rule-7558812137c64"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9419)

<a id="rule-e874cd57d3e40"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9566)

<a id="rule-c617c28fc78c9"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9371)

<a id="rule-3a13cca373632"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9518)

<a id="rule-7c8ace96c3768"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9396)

<a id="rule-8f1048cf46f4c"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L9543)

<a id="rule-e39c336458f48"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9371)

<a id="rule-ead9901960a5d"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L9518)

<a id="rule-bff3184ea7b05"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9396)

<a id="rule-fd054593b8d31"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9543)

<a id="rule-0b1cfa12cbc3c"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L8194)

<a id="rule-5ed6386f36725"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L9332)

<a id="rule-9d5f2a87df75e"></a> `GenerateSM103_TensorOp_fp4_ultra_UMMA_gemm_with_block_scaled`。尺寸 `instruction_sizes_1sm` 取 `[[128, 128, 96]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L9284)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
