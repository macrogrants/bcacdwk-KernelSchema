# PORTABLE · 内核配置如何取值（56）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2e77be77b577e"></a> `GenerateSM100_SparseTensorOp_32b_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L9919)

<a id="rule-b36fa37f44ad6"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8551)

<a id="rule-10c8237c2f74e"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8627)

<a id="rule-5a4296f62a3a6"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8503)

<a id="rule-686779a22eb3e"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8579)

<a id="rule-2b6664dbd8e55"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8528)

<a id="rule-b43e51cd2c286"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8604)

<a id="rule-3a2ee43982022"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8503)

<a id="rule-c1dc8a9ce2452"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8579)

<a id="rule-0a7e2bcbce5ea"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8528)

<a id="rule-f83ca70a380a9"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8604)

<a id="rule-b216a2576801a"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8598)

<a id="rule-8a5d1e79bad1b"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L8674)

<a id="rule-d54caf5309471"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8550)

<a id="rule-141f5c86be405"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L8626)

<a id="rule-09ae79a20a8ec"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8575)

<a id="rule-9fc9737576e29"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L8651)

<a id="rule-3758ddff00f08"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8550)

<a id="rule-f162df41006bf"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L8626)

<a id="rule-4558ba47f3a8b"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8575)

<a id="rule-388c1ef8f797b"></a> `GenerateSM100_SparseTensorOp_fp4_UMMA_gemm_with_block_scaled`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L8651)

<a id="rule-28f0f07bf59bb"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9244)

<a id="rule-9ae64ae00358d"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9279)

<a id="rule-3f20e11d0cabe"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10386)

<a id="rule-d056a8e33ff6d"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10421)

<a id="rule-eaf172e92c64c"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10338)

<a id="rule-9815ca1d3beac"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10373)

<a id="rule-ddd409c830290"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10363)

<a id="rule-d31d7faed6b38"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10398)

<a id="rule-105e99e841409"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10338)

<a id="rule-93db71578b4ba"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10373)

<a id="rule-dbf238f42f4b9"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10363)

<a id="rule-9904cadcb2969"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10398)

<a id="rule-8f8f8613c3c3d"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9267)

<a id="rule-110870fe16c50"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9302)

<a id="rule-6b4a8bb4c0c7d"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10409)

<a id="rule-717df18d6e506"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10444)

<a id="rule-9f6f445765b46"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10361)

<a id="rule-d159499e5fb6f"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10396)

<a id="rule-ba90b29965e1a"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10386)

<a id="rule-9caadddef3cef"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10421)

<a id="rule-a4dd4163065ec"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10361)

<a id="rule-0f60d5ac9e54a"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10396)

<a id="rule-7e17a2f3b8143"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10386)

<a id="rule-29fa84f59889a"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10421)

<a id="rule-3f0e68dc2b0ed"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9176)

<a id="rule-1917d2c35c99f"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10317)

<a id="rule-0e065e450b5e4"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10269)

<a id="rule-6fa9e6b83c459"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10294)

<a id="rule-883d422eba088"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10269)

<a id="rule-9fae7eca337f5"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10294)

<a id="rule-4c84f81fffc25"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9186)

<a id="rule-88f730df5a6cf"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10328)

<a id="rule-9c077a4eb3a4b"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10280)

<a id="rule-f41f78c4d9a5a"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10305)

<a id="rule-443240373df7c"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10280)

<a id="rule-d0a1ffb1efce4"></a> `GenerateSM100_SparseTensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10305)

<a id="rule-a9c769a6e455e"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9111)

<a id="rule-372f49b4b3fc5"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9142)

<a id="rule-1f907a552a374"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10252)

<a id="rule-e42bda52fd138"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10283)

<a id="rule-b5a12438ee96a"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10204)

<a id="rule-2d36674f7d992"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10235)

<a id="rule-b0e7ced474f6c"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10229)

<a id="rule-a7f588e0c7974"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10260)

<a id="rule-3aa2ffe4c65d2"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10204)

<a id="rule-cb6bd747cb96e"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10235)

<a id="rule-9bd693542daef"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10229)

<a id="rule-ef249470049c2"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10260)

<a id="rule-1a1bb783d8d27"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9130)

<a id="rule-ea79935772a7b"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9161)

<a id="rule-c42a4e216f8be"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10271)

<a id="rule-46a6f5ac665de"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10302)

<a id="rule-9a4c94c536989"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10223)

<a id="rule-8e5806b740b4c"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10254)

<a id="rule-758664dfc1165"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10248)

<a id="rule-7cc766f560d36"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10279)

<a id="rule-ac2cf149ca90a"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10223)

<a id="rule-912f4965ef757"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10254)

<a id="rule-9b4e7d2dd7aa6"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10248)

<a id="rule-52f51f77c3c25"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layout[0][1]` 取 `get_tma_alignment_elt(kernel_data_type['a_type']) * (2 if layout[0][0] == LayoutType.RowMajor else 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10279)

<a id="rule-46dd02363aa24"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9049)

<a id="rule-78e96d1d3d7ff"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10189)

<a id="rule-bbd76e88e0245"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10141)

<a id="rule-66278fda7004a"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10166)

<a id="rule-3565938caaf91"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10141)

<a id="rule-5740b3fc29673"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。坐标布局 `layouts` 取 `[[[LayoutType.RowMajor, -1], [LayoutType.ColumnMajor, -1], [LayoutType.RowMajor, -1]]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10166)

<a id="rule-d2f1a0e4b72e6"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9059)

<a id="rule-388f2561d6a7d"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10200)

<a id="rule-ad39fe1442e11"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10152)

<a id="rule-2d38d1fda9dbd"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10177)

<a id="rule-33d481be888b6"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10152)

<a id="rule-0f5f638d3ca76"></a> `GenerateSM100_SparseTensorOp_int8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L10177)

<a id="rule-24cf3f4aefffa"></a> `GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9383)

<a id="rule-2b8c9d8890c51"></a> `GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9445)

<a id="rule-44ad0e5dd6bc3"></a> `GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10526)

<a id="rule-159856df425c7"></a> `GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L10588)

<a id="rule-e83c498710ba0"></a> `GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10478)

<a id="rule-b3ce9e9146cc2"></a> `GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10540)

<a id="rule-1023a563fd77a"></a> `GenerateSM100_SparseTensorOp_mixed_8bits_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L10503)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
