# SM120 gemm · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-41b0b41584f536"></a> **`group_gemm`**。条件 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`。

<a id="type-41b0b41584f536-81fb75"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `std::conditional_t<SwapAB, DTypeSFB, DTypeSFA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L154)

<a id="type-41b0b41584f536-0fe4b8"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `std::conditional_t<SwapAB, DTypeSFA, DTypeSFB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L157)

<a id="type-41b0b41584f536-dd9273"></a> `ElementAMainloop` 的编码对象选择 `nv_float4_t`，其底层数据是 `ElementA`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L171)

<a id="type-41b0b41584f536-3d6ec2"></a> `ElementBMainloop` 的编码对象选择 `nv_float4_t`，其底层数据是 `ElementB`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L172)

<a id="type-41b0b41584f536-be6c77"></a> `ThreadBlockShape` 的形状在该实例绑定为 `Shape<Int<TileM>, Int<TileN>, Int<TileK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L180)

<a id="type-41b0b41584f536-90619e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::collective::KernelScheduleAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L186)

<a id="type-41b0b41584f536-ec6c1f"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `\ CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L194)

<a id="type-41b0b41584f536-9635cf"></a> 缩放表示 `ScaleConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L200)

<a id="type-41b0b41584f536-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L201)

<a id="type-41b0b41584f536-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L202)

<a id="type-751b9da45d5e99"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-751b9da45d5e99-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L59)

<a id="type-751b9da45d5e99-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L60)

<a id="type-751b9da45d5e99-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L64)

<a id="type-d30e052f1a3653"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d30e052f1a3653-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L73)

<a id="type-d30e052f1a3653-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L74)

<a id="type-d30e052f1a3653-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L81)

<a id="type-d30e052f1a3653-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L85)

<a id="type-d30e052f1a3653-d7c716"></a> 全局内存映射 `GmemLayoutSFC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L87)

<a id="type-66e390a57a73cd"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-66e390a57a73cd-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L71)

<a id="type-66e390a57a73cd-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L72)

<a id="type-66e390a57a73cd-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L79)

<a id="type-d33e12dc666c6e"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d33e12dc666c6e-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L71)

<a id="type-d33e12dc666c6e-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L72)

<a id="type-d33e12dc666c6e-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L79)

<a id="type-5676c5b3c75657"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-5676c5b3c75657-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L71)

<a id="type-5676c5b3c75657-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L72)

<a id="type-5676c5b3c75657-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L79)

<a id="type-6f878dc5c5e7d6"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6f878dc5c5e7d6-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L73)

<a id="type-6f878dc5c5e7d6-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L74)

<a id="type-6f878dc5c5e7d6-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L81)

<a id="type-6d7999c6eb539c"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6d7999c6eb539c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L72)

<a id="type-6d7999c6eb539c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L73)

<a id="type-6d7999c6eb539c-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L80)

<a id="type-033a54189f7b53"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-033a54189f7b53-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L59)

<a id="type-033a54189f7b53-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L60)

<a id="type-033a54189f7b53-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L64)

<a id="type-6b77b703af2373"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6b77b703af2373-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L59)

<a id="type-6b77b703af2373-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L60)

<a id="type-6b77b703af2373-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L64)

<a id="type-e6eb8f0200f18d"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e6eb8f0200f18d-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L72)

<a id="type-e6eb8f0200f18d-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L73)

<a id="type-e6eb8f0200f18d-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L80)

<a id="type-597aea9b5c0af2"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-597aea9b5c0af2-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L60)

<a id="type-597aea9b5c0af2-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L61)

<a id="type-597aea9b5c0af2-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L62)

<a id="type-597aea9b5c0af2-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L63)

<a id="type-597aea9b5c0af2-45e323"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L64)

<a id="type-597aea9b5c0af2-c22b88"></a> `MainloopTileShape` 的形状在该实例绑定为 `Shape<Int<128>, Int<128>, Int<256>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L82)

<a id="type-597aea9b5c0af2-0a89e6"></a> `EpilogueTileShape` 的形状在该实例绑定为 `Shape<Int<128>, Int<128>, Int<256>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L83)

<a id="type-597aea9b5c0af2-8cde22"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L85)

<a id="type-597aea9b5c0af2-08e1c7"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassBlockScaledSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L86)

<a id="type-597aea9b5c0af2-324516"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutATag`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutBTag`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MainloopTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L123)

<a id="type-7098ffffad0cbe"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-7098ffffad0cbe-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L59)

<a id="type-7098ffffad0cbe-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L60)

<a id="type-7098ffffad0cbe-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L64)

<a id="type-2e4f2f28a6c5a3"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-2e4f2f28a6c5a3-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L72)

<a id="type-2e4f2f28a6c5a3-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L73)

<a id="type-2e4f2f28a6c5a3-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f16.cu#L80)

<a id="type-2a57eeab4df965"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-2a57eeab4df965-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L73)

<a id="type-2a57eeab4df965-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L74)

<a id="type-2a57eeab4df965-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32.cu#L81)

<a id="type-6c266afb1e46d6"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6c266afb1e46d6-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L59)

<a id="type-6c266afb1e46d6-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L60)

<a id="type-6c266afb1e46d6-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L64)

<a id="type-9b9bf717defa7d"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-9b9bf717defa7d-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L59)

<a id="type-9b9bf717defa7d-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L60)

<a id="type-9b9bf717defa7d-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L64)

<a id="type-1b7714af903ff2"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-1b7714af903ff2-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L59)

<a id="type-1b7714af903ff2-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L60)

<a id="type-1b7714af903ff2-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L64)

<a id="type-7810c1e6bf64a3"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-7810c1e6bf64a3-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L59)

<a id="type-7810c1e6bf64a3-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L60)

<a id="type-7810c1e6bf64a3-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L61)

<a id="type-7810c1e6bf64a3-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L62)

<a id="type-7810c1e6bf64a3-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L64)

<a id="type-7810c1e6bf64a3-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L79)

<a id="type-7810c1e6bf64a3-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L80)

<a id="type-e47c60957e7944"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e47c60957e7944-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L59)

<a id="type-e47c60957e7944-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L60)

<a id="type-e47c60957e7944-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L64)

<a id="type-1b23e95c00793b"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-1b23e95c00793b-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L72)

<a id="type-1b23e95c00793b-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L73)

<a id="type-1b23e95c00793b-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L80)

<a id="type-9500afa7bb0b22"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-9500afa7bb0b22-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L59)

<a id="type-9500afa7bb0b22-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L60)

<a id="type-9500afa7bb0b22-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L64)

<a id="type-88ec393143c68f"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-88ec393143c68f-3288e5"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `mx_float6_t<float_e3m2_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L72)

<a id="type-88ec393143c68f-eb260b"></a> `ElementPairB` 的编码对象选择 `mx_float8_t`，其底层数据是 `float_e5m2_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L73)

<a id="type-88ec393143c68f-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L80)

<a id="type-34b0a29ff16ad0"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-34b0a29ff16ad0-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L59)

<a id="type-34b0a29ff16ad0-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L60)

<a id="type-34b0a29ff16ad0-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L61)

<a id="type-34b0a29ff16ad0-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L62)

<a id="type-34b0a29ff16ad0-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L64)

<a id="type-9ebdab705b7d05"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-9ebdab705b7d05-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L59)

<a id="type-9ebdab705b7d05-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L60)

<a id="type-9ebdab705b7d05-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L61)

<a id="type-9ebdab705b7d05-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L62)

<a id="type-9ebdab705b7d05-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L64)

<a id="type-65a46d3068cbef"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-65a46d3068cbef-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L72)

<a id="type-65a46d3068cbef-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L73)

<a id="type-65a46d3068cbef-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L80)

<a id="type-27360842b3b08d"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-27360842b3b08d-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L73)

<a id="type-27360842b3b08d-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L74)

<a id="type-27360842b3b08d-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L81)

<a id="type-27360842b3b08d-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L85)

<a id="type-27360842b3b08d-d7c716"></a> 全局内存映射 `GmemLayoutSFC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_narrow_output.cu#L87)

<a id="type-4bf3a072c8eaa9"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-4bf3a072c8eaa9-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L71)

<a id="type-4bf3a072c8eaa9-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L72)

<a id="type-4bf3a072c8eaa9-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L79)

<a id="type-d2cb8c1419cb6c"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d2cb8c1419cb6c-3288e5"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `mx_float6_t<float_e3m2_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L72)

<a id="type-d2cb8c1419cb6c-eb260b"></a> `ElementPairB` 的编码对象选择 `mx_float8_t`，其底层数据是 `float_e5m2_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L73)

<a id="type-d2cb8c1419cb6c-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf6_mxf8_f32_f32.cu#L80)

<a id="type-fbd392e50a4e00"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-fbd392e50a4e00-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L60)

<a id="type-fbd392e50a4e00-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L61)

<a id="type-fbd392e50a4e00-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L62)

<a id="type-fbd392e50a4e00-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L63)

<a id="type-fbd392e50a4e00-45e323"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L64)

<a id="type-fbd392e50a4e00-c22b88"></a> `MainloopTileShape` 的形状在该实例绑定为 `Shape<Int<128>, Int<128>, Int<256>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L82)

<a id="type-fbd392e50a4e00-0a89e6"></a> `EpilogueTileShape` 的形状在该实例绑定为 `Shape<Int<128>, Int<128>, Int<256>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L83)

<a id="type-fbd392e50a4e00-8cde22"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L85)

<a id="type-fbd392e50a4e00-08e1c7"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassBlockScaledSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L86)

<a id="type-fbd392e50a4e00-324516"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutATag`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutBTag`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MainloopTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L123)

<a id="type-183c8c17beb294"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-183c8c17beb294-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L72)

<a id="type-183c8c17beb294-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L73)

<a id="type-183c8c17beb294-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L80)

<a id="type-02580ee0215a6b"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-02580ee0215a6b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L72)

<a id="type-02580ee0215a6b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L73)

<a id="type-02580ee0215a6b-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16.cu#L80)

<a id="type-ac20d3ccfc5b30"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-ac20d3ccfc5b30-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L59)

<a id="type-ac20d3ccfc5b30-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L60)

<a id="type-ac20d3ccfc5b30-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L64)

<a id="type-e8eb035474cfce"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e8eb035474cfce-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L70)

<a id="type-e8eb035474cfce-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L71)

<a id="type-e8eb035474cfce-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L78)

<a id="type-67efe6fee61b6e"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-67efe6fee61b6e-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L60)

<a id="type-67efe6fee61b6e-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L61)

<a id="type-67efe6fee61b6e-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L62)

<a id="type-67efe6fee61b6e-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L63)

<a id="type-67efe6fee61b6e-45e323"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L64)

<a id="type-67efe6fee61b6e-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L66)

<a id="type-67efe6fee61b6e-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L77)

<a id="type-67efe6fee61b6e-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L78)

<a id="type-e106e007603e1b"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e106e007603e1b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L72)

<a id="type-e106e007603e1b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L73)

<a id="type-e106e007603e1b-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L80)

<a id="type-1dfe21574a57a7"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-1dfe21574a57a7-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L70)

<a id="type-1dfe21574a57a7-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L71)

<a id="type-1dfe21574a57a7-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L78)

<a id="type-74c5c0c3202991"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-74c5c0c3202991-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L59)

<a id="type-74c5c0c3202991-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L60)

<a id="type-74c5c0c3202991-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L64)

<a id="type-6aa87b5c7c1f28"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6aa87b5c7c1f28-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L59)

<a id="type-6aa87b5c7c1f28-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L60)

<a id="type-6aa87b5c7c1f28-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L61)

<a id="type-6aa87b5c7c1f28-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L62)

<a id="type-6aa87b5c7c1f28-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L64)

<a id="type-6aa87b5c7c1f28-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L79)

<a id="type-6aa87b5c7c1f28-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L80)

<a id="type-856ac2c4304a8d"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-856ac2c4304a8d-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L60)

<a id="type-856ac2c4304a8d-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L61)

<a id="type-856ac2c4304a8d-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L62)

<a id="type-856ac2c4304a8d-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L63)

<a id="type-856ac2c4304a8d-45e323"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L64)

<a id="type-856ac2c4304a8d-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L66)

<a id="type-856ac2c4304a8d-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L77)

<a id="type-856ac2c4304a8d-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L78)

<a id="type-da304e9bac50ff"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-da304e9bac50ff-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L59)

<a id="type-da304e9bac50ff-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L60)

<a id="type-da304e9bac50ff-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L64)

<a id="type-38ccc201f87820"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-38ccc201f87820-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L72)

<a id="type-38ccc201f87820-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L73)

<a id="type-38ccc201f87820-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_stream_k.cu#L80)

<a id="type-fe03f52cc79e61"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-fe03f52cc79e61-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L114)

<a id="type-fe03f52cc79e61-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L115)

<a id="type-fe03f52cc79e61-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L119)

<a id="type-7671b89de40b44"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-7671b89de40b44-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L117)

<a id="type-7671b89de40b44-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L118)

<a id="type-7671b89de40b44-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L122)

<a id="type-7671b89de40b44-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L137)

<a id="type-7671b89de40b44-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L138)

<a id="type-e299a7ba6f53c0"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e299a7ba6f53c0-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L117)

<a id="type-e299a7ba6f53c0-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L118)

<a id="type-e299a7ba6f53c0-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L122)

<a id="type-e299a7ba6f53c0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L137)

<a id="type-e299a7ba6f53c0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L138)

<a id="type-74e85a3279b74e"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-74e85a3279b74e-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L137)

<a id="type-74e85a3279b74e-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L138)

<a id="type-74e85a3279b74e-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L145)

<a id="type-4f3e5ba600341d"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-4f3e5ba600341d-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L114)

<a id="type-4f3e5ba600341d-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L115)

<a id="type-4f3e5ba600341d-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L119)

<a id="type-dcfb73b5794a50"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-dcfb73b5794a50-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L177)

<a id="type-dcfb73b5794a50-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L178)

<a id="type-dcfb73b5794a50-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L182)

<a id="type-dcfb73b5794a50-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L197)

<a id="type-dcfb73b5794a50-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L198)

<a id="type-9433c3c656647b"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-9433c3c656647b-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L177)

<a id="type-9433c3c656647b-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L178)

<a id="type-9433c3c656647b-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L182)

<a id="type-9433c3c656647b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L197)

<a id="type-9433c3c656647b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L198)

<a id="type-2374957ef2a0d1"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-2374957ef2a0d1-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L201)

<a id="type-2374957ef2a0d1-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L202)

<a id="type-2374957ef2a0d1-ab2f7b"></a> `TileShape` 的形状在该实例绑定为 128×32×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf4_mxf4_f32_f32.cu#L209)

[返回SM120 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
