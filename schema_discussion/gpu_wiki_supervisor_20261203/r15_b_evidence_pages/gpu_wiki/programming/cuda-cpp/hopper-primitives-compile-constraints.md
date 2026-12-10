# HOPPER primitives · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## 51_hopper_gett · `::main`

<a id="gate-dc02f4a1dbdb187d"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(BatModeStridesA{})` 必须等于 `rank(BatModeStridesC{})`。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L196)

<a id="gate-53eb5665ce4990fa"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(BatModeStridesB{})` 必须等于 `rank(BatModeStridesC{})`。 [cutlass@e8ecfad7 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L197)

<a id="gate-85c2a3bcf2ea91ec"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(ColModeStridesB{})` 必须等于 `rank(RowModeStridesC{})`。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L194)

<a id="gate-d52b64524e40978e"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(RedModeStridesA{})` 必须等于 `rank(RedModeStridesB{})`。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L195)

<a id="gate-0dde30a1bb42127e"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(RowModeStridesA{})` 必须等于 `rank(RowModeStridesC{})`。 [cutlass@e8ecfad7 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L193)

## 51_hopper_gett · `::make_stride_tuple`

<a id="gate-2c7e16f55d40201c"></a> `Rank` 必须大于 `1`。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L117)

## 52_hopper_gather_scatter_fusion · `ExampleRunner`

<a id="gate-9d9a65a4d5ee9cdd"></a> 以下任选一项：（同时满足：（`GatherModeM` 必须为真）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为真）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为真））。 [cutlass@e8ecfad7 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L245)

## tma_load_testbed · `::tma_test_device_cute`

<a id="gate-e842d446fe02079e"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L62)

<a id="gate-b9a9422f61d6b59a"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`tAsA 的 mode 1 长度` 必须等于 `1`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_load_testbed.hpp#L112)

## tma_mcast_load_testbed · `::tma_test_device_cute`

<a id="gate-9c8a43df878272ac"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L64)

## tma_store_testbed · `::tma_test_device_cute`

<a id="gate-f5a820b70b4bb035"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L61)

<a id="gate-7f85a58883977e03"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`tBsB 的 mode 1 长度` 必须等于 `1`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/hopper/tma_store_testbed.hpp#L110)

[返回HOPPER primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
