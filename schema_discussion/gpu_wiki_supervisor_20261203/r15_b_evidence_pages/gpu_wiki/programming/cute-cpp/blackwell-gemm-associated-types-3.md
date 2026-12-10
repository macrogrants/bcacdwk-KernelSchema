# BLACKWELL gemm · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-3376d3b98686bc"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3376d3b98686bc-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L130)

<a id="type-f3cbcfa339042d"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f3cbcfa339042d-9eac9a"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L150)

<a id="type-a9e82acb379481"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a9e82acb379481-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L128)

<a id="type-e8de6fdafd6cdc"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e8de6fdafd6cdc-9eac9a"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L150)

<a id="type-9e661201b4a04f"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9e661201b4a04f-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L128)

<a id="type-22c5b3c58dc02a"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-22c5b3c58dc02a-fe26de"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L143)

<a id="type-6b537a04e26b80"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6b537a04e26b80-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L128)

<a id="type-92547f8d6ea170"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-92547f8d6ea170-9eac9a"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L150)

<a id="type-a70d2467ffc850"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a70d2467ffc850-86e67f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L156)

<a id="type-a70d2467ffc850-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L180)

<a id="type-a70d2467ffc850-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L208)

<a id="type-a70d2467ffc850-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L220)

<a id="type-a70d2467ffc850-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L221)

<a id="type-a70d2467ffc850-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L229)

<a id="type-beeceec56622ee"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-beeceec56622ee-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L134)

<a id="type-975260a11c7d7f"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-975260a11c7d7f-86e67f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L156)

<a id="type-975260a11c7d7f-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L180)

<a id="type-975260a11c7d7f-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L208)

<a id="type-975260a11c7d7f-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L220)

<a id="type-975260a11c7d7f-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L221)

<a id="type-975260a11c7d7f-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L229)

<a id="type-39532f59fda7b0"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-39532f59fda7b0-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L136)

<a id="type-820608cf68a30e"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-820608cf68a30e-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L134)

<a id="type-52d98b850e4810"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-52d98b850e4810-9a5664"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L149)

<a id="type-52d98b850e4810-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L173)

<a id="type-52d98b850e4810-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L201)

<a id="type-52d98b850e4810-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L213)

<a id="type-52d98b850e4810-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L214)

<a id="type-52d98b850e4810-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L222)

<a id="type-dbd9c52aa76fad"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-dbd9c52aa76fad-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L136)

<a id="type-d64f952e2610b7"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d64f952e2610b7-86e67f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L156)

<a id="type-d64f952e2610b7-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L180)

<a id="type-d64f952e2610b7-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L208)

<a id="type-d64f952e2610b7-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L220)

<a id="type-d64f952e2610b7-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L221)

<a id="type-d64f952e2610b7-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L229)

<a id="type-5d01569f108e4b"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5d01569f108e4b-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L134)

<a id="type-dd328c6a1e17e5"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-dd328c6a1e17e5-86e67f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L156)

<a id="type-dd328c6a1e17e5-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L180)

<a id="type-dd328c6a1e17e5-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L208)

<a id="type-dd328c6a1e17e5-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L220)

<a id="type-dd328c6a1e17e5-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L221)

<a id="type-dd328c6a1e17e5-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L229)

<a id="type-06cdb6c0cacb0f"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-06cdb6c0cacb0f-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L134)

<a id="type-6c7e388bf68147"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6c7e388bf68147-9a5664"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L149)

<a id="type-6c7e388bf68147-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L173)

<a id="type-6c7e388bf68147-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L201)

<a id="type-6c7e388bf68147-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L213)

<a id="type-6c7e388bf68147-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L214)

<a id="type-6c7e388bf68147-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L222)

<a id="type-f8b367939af86f"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f8b367939af86f-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L134)

<a id="type-d41b39b5cfb093"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d41b39b5cfb093-86e67f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L156)

<a id="type-d41b39b5cfb093-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L180)

<a id="type-d41b39b5cfb093-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L208)

<a id="type-d41b39b5cfb093-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L220)

<a id="type-d41b39b5cfb093-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L221)

<a id="type-d41b39b5cfb093-0fbf6e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm100BlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L229)

<a id="type-839f940d4525ef"></a> **`MlaFwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-839f940d4525ef-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L385)

<a id="type-839f940d4525ef-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L386)

<a id="type-839f940d4525ef-1f97d7"></a> 问题形状类型 `ProblemShapeRegular` 在此特化采用 `tuple<int, int, tuple<int, int>, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L390)

<a id="type-839f940d4525ef-b99454"></a> 问题形状类型 `ProblemShapeVarlen` 在此特化采用 `tuple<VariableLength, VariableLength, tuple<int, int>, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L391)

<a id="type-839f940d4525ef-365f43"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `std::conditional_t<kIsVarlen, ProblemShapeVarlen, ProblemShapeRegular>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L392)

<a id="type-839f940d4525ef-2bee50"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L394)

<a id="type-839f940d4525ef-a730d8"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<tuple<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L395)

<a id="type-839f940d4525ef-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L396)

<a id="type-839f940d4525ef-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L397)

<a id="type-839f940d4525ef-2223c6"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L398)

<a id="type-839f940d4525ef-5381ee"></a> 回写路径 `OrderLoadEpilogue` 在此特化采用 `std::conditional_t<IsOrderLoadEpilogue, true_type, false_type>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L411)

<a id="type-ca5b379c15d5c7"></a> **`Sm100FmhaBwd`**。

<a id="type-ca5b379c15d5c7-89b3b9"></a> 问题形状类型 `ProblemShapeMLA` 在此特化采用 `decltype(to_bwd_shape(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/device/fmha_device_bwd.hpp#L141)

<a id="type-b0d7f1eb66a619"></a> **`dynamic_kernel_config`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b0d7f1eb66a619-53277f"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/95_blackwell_gemm_green_context/95_blackwell_gemm_green_context.cu#L156)

<a id="type-f054aebcaff3ea"></a> **`static_kernel_config`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f054aebcaff3ea-53277f"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/95_blackwell_gemm_green_context/95_blackwell_gemm_green_context.cu#L195)

[返回BLACKWELL gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
