# SM90 · 输入与测试条件（19）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f32406bbba291"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[1]` 小于 `16`） 或 （`cta_shape[1] % 8` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L329)

<a id="rule-3514f6171b25a"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[2]` 小于 `16`） 或 （`cta_shape[2] % 8` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L336)

<a id="rule-8df28d79fcaf1"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[2]` 小于 `16`） 或 （`cta_shape[2] % 8` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L336)

<a id="rule-6701719abd48e"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[2]` 小于 `16`） 或 （`cta_shape[2] % 8` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L336)

<a id="rule-f1c7a50b77d61"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp16`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `128`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L349)

<a id="rule-61dcae0bb0835"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp16`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `128`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L349)

<a id="rule-5143e19cfb7d4"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp16`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `128`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L349)

<a id="rule-115a7b06a2f7d"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp32`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `64`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L346)

<a id="rule-2fd655c6e5c2f"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp32`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `64`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L346)

<a id="rule-1be1cb8d1e3cf"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp32`） 且 （`cluster_shape[0]` 至少为 `256`） 且 （`cluster_shape[1]` 至少为 `256`） 且 （`cluster_shape[2]` 至少为 `64`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L346)

<a id="rule-a4298676d02ef"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp32`） 且 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `128`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L343)

<a id="rule-a68f279ba8fd9"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp32`） 且 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `128`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L343)

<a id="rule-856147c3c7893"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`is_fp32`） 且 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `128`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L343)

<a id="rule-c251f8b242d72"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`num_ctas_in_cluster` 大于 `16`） 或 （`num_ctas_in_cluster` 小于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L315)

<a id="rule-2e07403594064"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`num_ctas_in_cluster` 大于 `16`） 或 （`num_ctas_in_cluster` 小于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L315)

<a id="rule-0866478e940db"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`num_ctas_in_cluster` 大于 `16`） 或 （`num_ctas_in_cluster` 小于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L315)

<a id="rule-298325c467eae"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`tile_description.minimum_compute_capability` 不等于 `90`） 或 （`tile_description.maximum_compute_capability` 不等于 `90`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L283)

<a id="rule-52abc20ead15c"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`tile_description.minimum_compute_capability` 不等于 `90`） 或 （`tile_description.maximum_compute_capability` 不等于 `90`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L283)

<a id="rule-ea99f5ae230b0"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`tile_description.minimum_compute_capability` 不等于 `90`） 或 （`tile_description.maximum_compute_capability` 不等于 `90`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L283)

<a id="rule-5ae1837f5c2e2"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `256`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L340)

<a id="rule-f8ae387c6e842"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `256`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L340)

<a id="rule-b24ede9757d3f"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （（`cluster_shape[0]` 至少为 `128`） 或 （`cluster_shape[1]` 至少为 `128`）） 且 （`cluster_shape[2]` 至少为 `256`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L340)

<a id="rule-683a45e391ab3"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_VoidC_VoidD_AuxStoreF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L329)

<a id="rule-32cdb4d9e92be"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_VoidC_VoidD_AuxStoreNoSmemF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L393)

<a id="rule-5afdff6ea3928"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_VoidC_VoidD_AuxStoreF16_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L463)

<a id="rule-30f99145f2ea7"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 128x128x64_2x2x1_VoidC_VoidD_AuxStoreF32_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L533)

<a id="rule-17bb1cb57add9"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_WithC_VoidD_AuxStoreF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L603)

<a id="rule-798902b62e561"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_WithC_VoidD_AuxStoreF16_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L673)

<a id="rule-8408f2bd3b41e"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 128x128x64_2x2x1_WithC_VoidD_AuxStoreF32_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L743)

<a id="rule-4a789de093fc9"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_VoidC_VoidD_AuxStoreF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L329)

<a id="rule-da5f4882a9289"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_VoidC_VoidD_AuxStoreNoSmemF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L393)

<a id="rule-6272d387e4811"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_VoidC_VoidD_AuxStoreF16_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L463)

<a id="rule-c05361030bf54"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 128x128x64_2x2x1_VoidC_VoidD_AuxStoreF32_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L533)

<a id="rule-625a2881d3137"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_WithC_VoidD_AuxStoreF16_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L603)

<a id="rule-b703998c205c3"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_WithC_VoidD_AuxStoreF16_ColumnMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L673)

<a id="rule-d9b18843ee5bd"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 128x128x64_2x2x1_WithC_VoidD_AuxStoreF32_RowMajor`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_store.cu#L743)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
