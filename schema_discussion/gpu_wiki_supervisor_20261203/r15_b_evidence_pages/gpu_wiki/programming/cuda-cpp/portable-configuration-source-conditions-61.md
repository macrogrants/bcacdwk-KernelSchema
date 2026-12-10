# PORTABLE · 内核配置如何取值（61）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-14713843d1af5"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7487)

<a id="rule-e9885cc0083d1"></a> `GenerateSM100_TensorOp_fp8_UMMA_alignx_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7487)

<a id="rule-6be0855f49a75"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_multiplier` 取 `(cluster_shape[0] // 2, cluster_shape[1], cluster_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9790)

<a id="rule-643dc34e7ea15"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_multiplier` 取 `(cluster_shape[0] // 2, cluster_shape[1], cluster_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11162)

<a id="rule-975a393dce0a8"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_multiplier` 取 `(cluster_shape[0] // 2, cluster_shape[1], cluster_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10888)

<a id="rule-8ab618ef5c5b2"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_multiplier` 取 `(cluster_shape[0] // 2, cluster_shape[1], cluster_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11139)

<a id="rule-94d96d82fab33"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_multiplier` 取 `(cluster_shape[0] // 2, cluster_shape[1], cluster_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10888)

<a id="rule-95cfbf59f427a"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_multiplier` 取 `(cluster_shape[0] // 2, cluster_shape[1], cluster_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11139)

<a id="rule-ab92fdb39e469"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9718)

<a id="rule-7e74eb06e5e4a"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11090)

<a id="rule-adf8df5817fdb"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10816)

<a id="rule-b475e530dae39"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11067)

<a id="rule-1245021609684"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10816)

<a id="rule-1d478400f4f22"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11067)

<a id="rule-60dfedbf49e61"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9783)

<a id="rule-cd329587e4679"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11155)

<a id="rule-83eee29e74881"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10881)

<a id="rule-e29491e935494"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11132)

<a id="rule-58aaa410e6614"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10881)

<a id="rule-34f3f5d887770"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11132)

<a id="rule-161f94c7b2ccd"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9723)

<a id="rule-84c4d3513e5bf"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9788)

<a id="rule-3399994d2691d"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11095)

<a id="rule-bec028e6855e6"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11160)

<a id="rule-2165e757565f1"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10821)

<a id="rule-b713cd5a92014"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10886)

<a id="rule-56e10e045f45d"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11072)

<a id="rule-8c3266c25db8f"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11137)

<a id="rule-bdb03ee04bd12"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10821)

<a id="rule-0beeefb010402"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10886)

<a id="rule-33f0563d1f652"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11072)

<a id="rule-a7ef4ad0e81ba"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11137)

<a id="rule-0684c645b9014"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9698)

<a id="rule-8a7dc23d34eb6"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11070)

<a id="rule-375e3a8f6accb"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10796)

<a id="rule-0e142a98bff70"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11047)

<a id="rule-5f899720b8c3d"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10796)

<a id="rule-09aa6dda482d0"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11047)

<a id="rule-ad9b2bc4d9861"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9732)

<a id="rule-66379309e15d0"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9797)

<a id="rule-3faf9cce1314e"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11104)

<a id="rule-94d6bca0f1ffd"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11169)

<a id="rule-14299e7624dd2"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10830)

<a id="rule-9420069265a94"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10895)

<a id="rule-d0b75c5576aef"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11081)

<a id="rule-917278f0ba41d"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11146)

<a id="rule-1c7baf6f54076"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10830)

<a id="rule-ec59efa310886"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10895)

<a id="rule-a1d074011a0c6"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11081)

<a id="rule-730693e1fe531"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。计数 `warp_count` 取 `[4, 1, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11146)

<a id="rule-c633ae86c0b90"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9720)

<a id="rule-a71d3580f8986"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11092)

<a id="rule-3f31003ff65c8"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10818)

<a id="rule-9ac6e61ee859a"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11069)

<a id="rule-e0137c75ab799"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10818)

<a id="rule-193e3ffad7375"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 1, 1], [1, 2, 1], [1, 4, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11069)

<a id="rule-5640b141241f2"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9785)

<a id="rule-08346587f8b57"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11157)

<a id="rule-6853aac97bd05"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10883)

<a id="rule-070ea30d3f76b"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11134)

<a id="rule-56afe28408de1"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10883)

<a id="rule-d916a0a4bdf1b"></a> `GenerateSM100_TensorOp_fp8_UMMA_conv3x`。分支 `thor_sm in manifest.compute_capabilities_baseline`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1]]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11134)

<a id="rule-f93318871d3ae"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。cluster 配置 `cluster_shapes_1sm` 取 `[[1, 2, 1], [2, 1, 1], [1, 1, 1], [1, 4, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7174)

<a id="rule-1f5d34d9d9f50"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。cluster 配置 `cluster_shapes_2sm` 取 `[[2, 1, 1], [2, 2, 1], [2, 4, 1], [4, 1, 1], [4, 2, 1], [4, 4, 1], DynamicClusterShape]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7383)

<a id="rule-3506f38b65036"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7081)

<a id="rule-ea089cfb75cf5"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7207)

<a id="rule-7a97c50382a4d"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7215)

<a id="rule-3a3198d5d15dc"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7344)

<a id="rule-bcb72d171012c"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7204)

<a id="rule-e7cbca84fd611"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7333)

<a id="rule-2f9b5c0c73050"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7204)

<a id="rule-13d01301e85b3"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7333)

<a id="rule-7d5bcd3e7ed2a"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7184)

<a id="rule-6cde6e0701528"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7388)

<a id="rule-fbdb900a15fd9"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7204)

<a id="rule-7d7b77b43bbe5"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7333)

<a id="rule-a3e9a9aa7ab42"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7204)

<a id="rule-24805f5b3d1a2"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。tile 配置 `tile_descriptions` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7333)

<a id="rule-e191623ba4cad"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7192)

<a id="rule-dd40220c2fca3"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7318)

<a id="rule-9bf58361d9fe9"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7326)

<a id="rule-b98cf40cb4713"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7455)

<a id="rule-c52d3416b8435"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7315)

<a id="rule-c8ed4edf3462f"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7444)

<a id="rule-c323c8c8d9d90"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7315)

<a id="rule-c2d64d5bebdd2"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7444)

<a id="rule-42df5e6148dbe"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7295)

<a id="rule-c4f95b1c3f95f"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7499)

<a id="rule-221d869735f08"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7315)

<a id="rule-9553393a2df01"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7444)

<a id="rule-fea8d09150b05"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7315)

<a id="rule-50a7e09f3a29b"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。坐标布局 `layout[2][1]` 取 `128 // DataTypeSize[data_types[0]['d_type']]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7444)

<a id="rule-0a0afbdec33eb"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `kernel_schedule` 取 `KernelScheduleType.TmaWarpSpecialized1SmSm100 if not grouped else KernelScheduleType.PtrArrayTmaWarpSpecialized1SmSm100`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7304)

<a id="rule-a80849e1e8367"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `kernel_schedule` 取 `KernelScheduleType.TmaWarpSpecialized2SmSm100 if not grouped else KernelScheduleType.PtrArrayTmaWarpSpecialized2SmSm100`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/generator.py#L7515)

<a id="rule-fa27bb06de03d"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L7075)

<a id="rule-6001208b8bad9"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L7209)

<a id="rule-6e85296a23e2e"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L7198)

<a id="rule-6622f63b967d7"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L7198)

<a id="rule-a4fd34c4bd2a9"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L7198)

<a id="rule-8f2551c6c3381"></a> `GenerateSM100_TensorOp_fp8_UMMA_gemm`。调度 `tile_schedulers` 取 `[TileSchedulerType.Default, TileSchedulerType.StreamK]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L7198)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
