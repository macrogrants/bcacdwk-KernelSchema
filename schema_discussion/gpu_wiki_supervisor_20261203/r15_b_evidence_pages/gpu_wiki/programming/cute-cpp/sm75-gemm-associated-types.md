# SM75 gemm · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-2278a5fcfb0185"></a> **`mma_pipelined_wmma_sm75`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM75_ENABLED，编译分支 defined(CUTLASS_SUBBYTE_INTEGER_MATRIX_MULTIPLY_ENABLED)`。

<a id="type-2278a5fcfb0185-366ad7"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm75.cu#L207)

<a id="type-2278a5fcfb0185-096313"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm75.cu#L242)

<a id="type-2278a5fcfb0185-f81b6e"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm75.cu#L276)

<a id="type-b5b8aaf18dc88c"></a> **`mma_pipelined_wmma_sm75`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM75_ENABLED，编译分支 defined(CUTLASS_SUBBYTE_INTEGER_MATRIX_MULTIPLY_ENABLED)`。

<a id="type-b5b8aaf18dc88c-366ad7"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm75.cu#L207)

<a id="type-b5b8aaf18dc88c-096313"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm75.cu#L242)

<a id="type-b5b8aaf18dc88c-f81b6e"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm75.cu#L276)

<a id="type-8054ddd785b31b"></a> **`mma_singlestage_wmma_sm75`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM75_ENABLED，编译分支 defined(CUTLASS_SUBBYTE_INTEGER_MATRIX_MULTIPLY_ENABLED)`。

<a id="type-8054ddd785b31b-366ad7"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm75.cu#L207)

<a id="type-8054ddd785b31b-096313"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm75.cu#L242)

<a id="type-8054ddd785b31b-f81b6e"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm75.cu#L276)

<a id="type-4d0ef774f9bb11"></a> **`mma_singlestage_wmma_sm75`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM75_ENABLED，编译分支 defined(CUTLASS_SUBBYTE_INTEGER_MATRIX_MULTIPLY_ENABLED)`。

<a id="type-4d0ef774f9bb11-366ad7"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm75.cu#L207)

<a id="type-4d0ef774f9bb11-096313"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm75.cu#L242)

<a id="type-4d0ef774f9bb11-f81b6e"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm75.cu#L276)

<a id="type-2808e73a5e53e8"></a> **`conv2d_fprop_with_broadcast_sm75`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-2808e73a5e53e8-aed0ef"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationBiasElementwise< half_t, float, float, half_t, half_t, 8, epilogue::thread::ReLu<float> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L58)

<a id="type-1e7f625a5ccac9"></a> **`gemm_sm75`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-1e7f625a5ccac9-c30e19"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm75.cu#L67)

<a id="type-a0d530fce1f8c0"></a> **`gemm_sm75`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-a0d530fce1f8c0-c30e19"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm75.cu#L67)

<a id="type-ff4d3b791f9693"></a> **`wmma_sm75`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_SM75_ENABLED)`。

<a id="type-ff4d3b791f9693-185b9e"></a> 运算类型 `WmmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm75.cu#L69)

<a id="type-67da4dce2d526e"></a> **`wmma_sm75`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_SM75_ENABLED)`。

<a id="type-67da4dce2d526e-185b9e"></a> 运算类型 `WmmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm75.cu#L69)

<a id="type-bf086c53a02667"></a> **`::Conv2dFpropSM75TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-bf086c53a02667-15b985"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 8, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L113)

<a id="type-fb289189fdb7e5"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-fb289189fdb7e5-bd2925"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L582)

<a id="type-fb289189fdb7e5-bd7b7d"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L614)

<a id="type-fb289189fdb7e5-a826ab"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L646)

<a id="type-fb289189fdb7e5-096313"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L678)

<a id="type-fb289189fdb7e5-9e59b4"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L710)

<a id="type-fb289189fdb7e5-0ff580"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L742)

<a id="type-fb289189fdb7e5-e9cd4c"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L774)

<a id="type-fb289189fdb7e5-f0c261"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L840)

<a id="type-fb289189fdb7e5-366ad7"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1194)

<a id="type-fb289189fdb7e5-c6433c"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×32×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1226)

<a id="type-fb289189fdb7e5-c53476"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×32×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1258)

<a id="type-fb289189fdb7e5-b1243a"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1290)

<a id="type-fb289189fdb7e5-c9f636"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1354)

<a id="type-fb289189fdb7e5-e131ec"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1386)

<a id="type-fb289189fdb7e5-eb6a9f"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1418)

<a id="type-fb289189fdb7e5-660836"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1484)

<a id="type-fb289189fdb7e5-f81b6e"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1806)

<a id="type-fb289189fdb7e5-50cece"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×32×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1839)

<a id="type-fb289189fdb7e5-e9838d"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×32×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1872)

<a id="type-fb289189fdb7e5-2a6d12"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1905)

<a id="type-fb289189fdb7e5-0d35ac"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1971)

<a id="type-fb289189fdb7e5-717182"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×128×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2004)

<a id="type-fb289189fdb7e5-a8d406"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×128×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2037)

<a id="type-fb289189fdb7e5-44a2df"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2105)

<a id="type-e21731bb9645d4"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-e21731bb9645d4-bd2925"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L582)

<a id="type-e21731bb9645d4-bd7b7d"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L614)

<a id="type-e21731bb9645d4-a826ab"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L646)

<a id="type-e21731bb9645d4-096313"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L678)

<a id="type-e21731bb9645d4-9e59b4"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L710)

<a id="type-e21731bb9645d4-0ff580"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L742)

<a id="type-e21731bb9645d4-e9cd4c"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L774)

<a id="type-e21731bb9645d4-f0c261"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L840)

<a id="type-e21731bb9645d4-366ad7"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1194)

<a id="type-e21731bb9645d4-c6433c"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×32×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1226)

<a id="type-e21731bb9645d4-c53476"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×32×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1258)

<a id="type-e21731bb9645d4-b1243a"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1290)

<a id="type-e21731bb9645d4-c9f636"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1354)

<a id="type-e21731bb9645d4-e131ec"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1386)

<a id="type-e21731bb9645d4-eb6a9f"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1418)

<a id="type-e21731bb9645d4-660836"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1484)

<a id="type-e21731bb9645d4-f81b6e"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1806)

<a id="type-e21731bb9645d4-50cece"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×32×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1839)

<a id="type-e21731bb9645d4-e9838d"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×32×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1872)

<a id="type-e21731bb9645d4-2a6d12"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 32×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1905)

<a id="type-e21731bb9645d4-0d35ac"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×64×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1971)

<a id="type-e21731bb9645d4-717182"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 64×128×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2004)

<a id="type-e21731bb9645d4-a8d406"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 128×128×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2037)

<a id="type-e21731bb9645d4-44a2df"></a> `ThreadBlockShape` 的M/N/K 形状在该实例绑定为 256×128×512。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2105)

<a id="type-b9dfdd6ebdcf98"></a> **`::operator()`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_ENABLED)，编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-b9dfdd6ebdcf98-d31687"></a> 每线程片段类型 `WmmaFragmentA` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_a, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::row_major>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm75.h#L1236)

<a id="type-b9dfdd6ebdcf98-11ab71"></a> 每线程片段类型 `WmmaFragmentB` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_b, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::col_major>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm75.h#L1244)

<a id="type-b9dfdd6ebdcf98-20ab6c"></a> 每线程片段类型 `WmmaFragmentC` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::accumulator, Shape::kM, Shape::kN, Shape::kK, int>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/arch/mma_sm75.h#L1252)

<a id="type-403e8cb8601e70"></a> **`::operator()`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_ENABLED)，编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-403e8cb8601e70-d31687"></a> 每线程片段类型 `WmmaFragmentA` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_a, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::row_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm75.h#L740)

<a id="type-403e8cb8601e70-11ab71"></a> 每线程片段类型 `WmmaFragmentB` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_b, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::col_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm75.h#L748)

<a id="type-403e8cb8601e70-20ab6c"></a> 每线程片段类型 `WmmaFragmentC` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::accumulator, Shape::kM, Shape::kN, Shape::kK, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm75.h#L756)

<a id="type-0ccd5f2c3c4c52"></a> **`::operator()`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_ENABLED)，编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-0ccd5f2c3c4c52-d31687"></a> 每线程片段类型 `WmmaFragmentA` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_a, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::row_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm75.h#L740)

<a id="type-0ccd5f2c3c4c52-11ab71"></a> 每线程片段类型 `WmmaFragmentB` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::matrix_b, Shape::kM, Shape::kN, Shape::kK, nvcuda::wmma::experimental::precision::b1, nvcuda::wmma::col_major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm75.h#L748)

<a id="type-0ccd5f2c3c4c52-20ab6c"></a> 每线程片段类型 `WmmaFragmentC` 在此特化采用 `nvcuda::wmma::fragment< nvcuda::wmma::accumulator, Shape::kM, Shape::kN, Shape::kK, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm75.h#L756)

<a id="type-7563c239c1e34e"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm75_rf_res`**。

<a id="type-7563c239c1e34e-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L159)

<a id="type-7563c239c1e34e-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L160)

<a id="type-7563c239c1e34e-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L161)

<a id="type-7563c239c1e34e-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L162)

<a id="type-4fe1f6148ef644"></a> **`::run_fused_conv2d_fprop_optimized_f16_sm75_shmem`**。

<a id="type-4fe1f6148ef644-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L159)

<a id="type-4fe1f6148ef644-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L160)

<a id="type-4fe1f6148ef644-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L161)

<a id="type-4fe1f6148ef644-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L162)

<a id="type-0874f6c21b9923"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm75_rf_res`**。

<a id="type-0874f6c21b9923-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L160)

<a id="type-0874f6c21b9923-eed015"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 16×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L161)

<a id="type-0874f6c21b9923-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L162)

<a id="type-0874f6c21b9923-272472"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 16×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L163)

<a id="type-624d194781df2b"></a> **`::run_fused_conv2d_fprop_optimized_s8_sm75_shmem`**。

<a id="type-624d194781df2b-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L158)

<a id="type-624d194781df2b-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L159)

<a id="type-624d194781df2b-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L160)

<a id="type-624d194781df2b-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L161)

<a id="type-e0e703904396a8"></a> **`::run_fused_gemm_f16_rf_res`**。

<a id="type-e0e703904396a8-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L141)

<a id="type-e0e703904396a8-1a3586"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L142)

<a id="type-e0e703904396a8-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L143)

<a id="type-e0e703904396a8-43e7bf"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L144)

<a id="type-a5c257b39cad91"></a> **`::run_fused_gemm_f16_rf_res`**。

<a id="type-a5c257b39cad91-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L141)

<a id="type-a5c257b39cad91-1a3586"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L142)

<a id="type-a5c257b39cad91-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L143)

<a id="type-a5c257b39cad91-43e7bf"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L144)

<a id="type-fc0e7568ccd3da"></a> **`::run_fused_gemm_f16_shmem`**。

<a id="type-fc0e7568ccd3da-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L140)

<a id="type-fc0e7568ccd3da-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L141)

<a id="type-fc0e7568ccd3da-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L142)

<a id="type-fc0e7568ccd3da-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L143)

<a id="type-37f6322abc1da1"></a> **`::run_fused_gemm_f16_shmem`**。

<a id="type-37f6322abc1da1-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L140)

<a id="type-37f6322abc1da1-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L141)

<a id="type-37f6322abc1da1-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L142)

<a id="type-37f6322abc1da1-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L143)

<a id="type-24b094cffe5ef9"></a> **`::run_fused_gemm_s8_rf_res`**。

<a id="type-24b094cffe5ef9-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L141)

<a id="type-24b094cffe5ef9-1a3586"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L142)

<a id="type-24b094cffe5ef9-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L143)

<a id="type-24b094cffe5ef9-43e7bf"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L144)

<a id="type-add4a0104f8eca"></a> **`::run_fused_gemm_s8_rf_res`**。

<a id="type-add4a0104f8eca-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L141)

<a id="type-add4a0104f8eca-1a3586"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L142)

<a id="type-add4a0104f8eca-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L143)

<a id="type-add4a0104f8eca-43e7bf"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L144)

<a id="type-d4c12e5bf50381"></a> **`::run_fused_gemm_s8_shmem`**。

<a id="type-d4c12e5bf50381-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L139)

<a id="type-d4c12e5bf50381-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L140)

<a id="type-d4c12e5bf50381-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L141)

<a id="type-d4c12e5bf50381-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L142)

<a id="type-8e5bf17fa56302"></a> **`::run_fused_gemm_s8_shmem`**。

<a id="type-8e5bf17fa56302-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L139)

<a id="type-8e5bf17fa56302-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L140)

<a id="type-8e5bf17fa56302-bff158"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×256×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L141)

<a id="type-8e5bf17fa56302-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L142)

<a id="type-7beeb8fa569380"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm75`**。

<a id="type-7beeb8fa569380-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L75)

<a id="type-7beeb8fa569380-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L76)

<a id="type-7beeb8fa569380-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L77)

<a id="type-7beeb8fa569380-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_rf.cu#L78)

<a id="type-799dc1acfb0404"></a> **`::run_nonfused_conv2d_fprop_optimized_f16_sm75`**。

<a id="type-799dc1acfb0404-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L75)

<a id="type-799dc1acfb0404-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L76)

<a id="type-799dc1acfb0404-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L77)

<a id="type-799dc1acfb0404-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm75_shmem.cu#L78)

<a id="type-92e64f0ae24cb5"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm75`**。

<a id="type-92e64f0ae24cb5-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L74)

<a id="type-92e64f0ae24cb5-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L75)

<a id="type-92e64f0ae24cb5-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L76)

<a id="type-92e64f0ae24cb5-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_shmem.cu#L77)

<a id="type-07aa64255a6202"></a> **`::run_nonfused_conv2d_fprop_optimized_s8_sm75`**。

<a id="type-07aa64255a6202-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L75)

<a id="type-07aa64255a6202-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L76)

<a id="type-07aa64255a6202-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L77)

<a id="type-07aa64255a6202-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm75_rf.cu#L78)

<a id="type-376ff279ebccf2"></a> **`::run_nonfused_gemm_f16`**。

<a id="type-376ff279ebccf2-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L63)

<a id="type-376ff279ebccf2-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L64)

<a id="type-376ff279ebccf2-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L65)

<a id="type-376ff279ebccf2-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L66)

<a id="type-0dab39e704b3f1"></a> **`::run_nonfused_gemm_f16`**。

<a id="type-0dab39e704b3f1-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L63)

<a id="type-0dab39e704b3f1-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L64)

<a id="type-0dab39e704b3f1-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L65)

<a id="type-0dab39e704b3f1-a4b9cd"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L66)

<a id="type-054afe52773f6d"></a> **`::run_nonfused_gemm_f16`**。

<a id="type-054afe52773f6d-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L63)

<a id="type-054afe52773f6d-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L64)

<a id="type-054afe52773f6d-065b6c"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L65)

<a id="type-054afe52773f6d-a4b9cd"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_rf.cu#L66)

<a id="type-fd6b889607f9fa"></a> **`::run_nonfused_gemm_f16`**。

<a id="type-fd6b889607f9fa-45c194"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L63)

<a id="type-fd6b889607f9fa-fdb68b"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L64)

<a id="type-fd6b889607f9fa-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L65)

<a id="type-fd6b889607f9fa-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm75_shmem.cu#L66)

<a id="type-ddfcbc7de74eb2"></a> **`::run_nonfused_gemm_s8`**。

<a id="type-ddfcbc7de74eb2-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L63)

<a id="type-ddfcbc7de74eb2-81e379"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L64)

<a id="type-ddfcbc7de74eb2-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L65)

<a id="type-ddfcbc7de74eb2-ca273d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L66)

<a id="type-1e05de546ba25b"></a> **`::run_nonfused_gemm_s8`**。

<a id="type-1e05de546ba25b-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L62)

<a id="type-1e05de546ba25b-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L63)

<a id="type-1e05de546ba25b-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L64)

<a id="type-1e05de546ba25b-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L65)

<a id="type-3bbd630595e46a"></a> **`::run_nonfused_gemm_s8`**。

<a id="type-3bbd630595e46a-88e218"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 128×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L62)

<a id="type-3bbd630595e46a-d02ef3"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L63)

<a id="type-3bbd630595e46a-b0ce5f"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L64)

<a id="type-3bbd630595e46a-e23f37"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_shmem.cu#L65)

<a id="type-1a3aa4d824a22c"></a> **`::run_nonfused_gemm_s8`**。

<a id="type-1a3aa4d824a22c-2828b3"></a> `ThreadblockShape0` 的M/N/K 形状在该实例绑定为 64×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L63)

<a id="type-1a3aa4d824a22c-81e379"></a> `WarpShape0` 的M/N/K 形状在该实例绑定为 32×32×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L64)

<a id="type-1a3aa4d824a22c-7d2797"></a> `ThreadblockShape1` 的M/N/K 形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L65)

<a id="type-1a3aa4d824a22c-ca273d"></a> `WarpShape1` 的M/N/K 形状在该实例绑定为 32×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm75_rf.cu#L66)

<a id="type-3f2ad80d11e2bc"></a> **`ColumnMajorTensorOpMultiplicandCongruous`**。

<a id="type-3f2ad80d11e2bc-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L459)

<a id="type-1d0746c601a974"></a> **`ColumnMajorTensorOpMultiplicandCongruous`**。

<a id="type-1d0746c601a974-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L455)

<a id="type-8a5f2095600d99"></a> **`ColumnMajorTensorOpMultiplicandCrosswise`**。

<a id="type-8a5f2095600d99-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L774)

<a id="type-8a0b18346eca54"></a> **`ColumnMajorTensorOpMultiplicandCrosswise`**。

<a id="type-8a0b18346eca54-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L766)

<a id="type-7527619fc2c369"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-7527619fc2c369-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L123)

<a id="type-7527619fc2c369-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L136)

<a id="type-7527619fc2c369-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L149)

<a id="type-7527619fc2c369-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L150)

<a id="type-7527619fc2c369-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L161)

<a id="type-7527619fc2c369-103217"></a> MMA warp 级运算 `WarpMmaTensorOp0` 随 `MmaCore0` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L174)

<a id="type-7527619fc2c369-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L175)

<a id="type-7527619fc2c369-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L176)

<a id="type-7527619fc2c369-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L177)

<a id="type-7527619fc2c369-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L180)

<a id="type-7527619fc2c369-a6805e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1 >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L227)

<a id="type-7527619fc2c369-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L236)

<a id="type-7527619fc2c369-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L309)

<a id="type-7527619fc2c369-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L327)

<a id="type-7527619fc2c369-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L352)

<a id="type-7527619fc2c369-4d16f7"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::ColumnMajorInterleaved<16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_smem_accumulator_sm75.h#L371)

<a id="type-d789d296f9f371"></a> **`DefaultB2bConv2dFprop`**。

<a id="type-d789d296f9f371-81c7a0"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L123)

<a id="type-d789d296f9f371-dc55fd"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L136)

<a id="type-d789d296f9f371-91fd9c"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L149)

<a id="type-d789d296f9f371-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L158)

<a id="type-d789d296f9f371-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L159)

<a id="type-d789d296f9f371-396bab"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L175)

<a id="type-d789d296f9f371-0a3453"></a> MMA warp 级运算 `WarpMmaTensorOp1` 随 `MmaCore1` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L188)

<a id="type-d789d296f9f371-859928"></a> 矩阵乘加路径 `MmaPolicy0` 随 `MmaCore0` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L189)

<a id="type-d789d296f9f371-1ff7fa"></a> 矩阵乘加路径 `MmaPolicy1` 随 `MmaCore1` 的关联类型 `MmaPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L190)

<a id="type-d789d296f9f371-a6805e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape1, WarpMmaTensorOp1, 1, EpilogueOutputOp1 >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L213)

<a id="type-d789d296f9f371-c782a2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::B2bImplicitGemmConvolution< B2bMma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L222)

<a id="type-d789d296f9f371-e15003"></a> 线程到元素的映射 `ThreadMapA0` 随 `MmaCore0` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L294)

<a id="type-d789d296f9f371-01cccc"></a> 线程到元素的映射 `ThreadMapB0` 随 `MmaCore0` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L312)

<a id="type-d789d296f9f371-3e0eb4"></a> 坐标到存储偏移的映射 `AccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L325)

<a id="type-d789d296f9f371-46ab82"></a> 线程到元素的映射 `ThreadMapB1` 随 `MmaCore1` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/default_b2b_conv2d_fprop_sm75.h#L351)

<a id="type-b903a03a2e918f"></a> **`DefaultMmaCore`**。

<a id="type-b903a03a2e918f-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L103)

<a id="type-b903a03a2e918f-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L146)

<a id="type-b903a03a2e918f-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L153)

<a id="type-b903a03a2e918f-a42132"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L206)

<a id="type-b903a03a2e918f-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L299)

<a id="type-b903a03a2e918f-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L303)

<a id="type-b903a03a2e918f-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L554)

<a id="type-b903a03a2e918f-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L638)

<a id="type-b903a03a2e918f-574c85"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L709)

<a id="type-b903a03a2e918f-17037c"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous<sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L713)

<a id="type-b903a03a2e918f-31f241"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise<sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L850)

<a id="type-b903a03a2e918f-c6f1aa"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L855)

<a id="type-b903a03a2e918f-992479"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L983)

<a id="type-b903a03a2e918f-b74497"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L987)

<a id="type-b903a03a2e918f-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1252)

<a id="type-b903a03a2e918f-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1256)

<a id="type-b903a03a2e918f-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1270)

<a id="type-b903a03a2e918f-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1287)

<a id="type-78b4f1cf63d081"></a> **`DefaultMmaCore`**。

<a id="type-78b4f1cf63d081-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L103)

<a id="type-78b4f1cf63d081-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L146)

<a id="type-78b4f1cf63d081-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L153)

<a id="type-78b4f1cf63d081-a42132"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L206)

<a id="type-78b4f1cf63d081-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L299)

<a id="type-78b4f1cf63d081-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L303)

<a id="type-78b4f1cf63d081-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L554)

<a id="type-78b4f1cf63d081-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L638)

<a id="type-78b4f1cf63d081-574c85"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L709)

<a id="type-78b4f1cf63d081-17037c"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous<sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L713)

<a id="type-78b4f1cf63d081-31f241"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise<sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L850)

<a id="type-78b4f1cf63d081-c6f1aa"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L855)

<a id="type-78b4f1cf63d081-992479"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L983)

<a id="type-78b4f1cf63d081-b74497"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L987)

<a id="type-78b4f1cf63d081-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1252)

<a id="type-78b4f1cf63d081-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1256)

<a id="type-78b4f1cf63d081-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1270)

<a id="type-78b4f1cf63d081-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1287)

<a id="type-9cda10ac5fa3cc"></a> **`DefaultMmaCore`**。

<a id="type-9cda10ac5fa3cc-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L103)

<a id="type-9cda10ac5fa3cc-9976db"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, int(128 / sizeof(ElementA))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L132)

<a id="type-9cda10ac5fa3cc-dee020"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, int(128 / sizeof(ElementB))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L137)

<a id="type-9cda10ac5fa3cc-a42132"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L188)

<a id="type-9cda10ac5fa3cc-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L281)

<a id="type-9cda10ac5fa3cc-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L285)

<a id="type-9cda10ac5fa3cc-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L526)

<a id="type-9cda10ac5fa3cc-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L602)

<a id="type-9cda10ac5fa3cc-574c85"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L673)

<a id="type-9cda10ac5fa3cc-17037c"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous<sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L677)

<a id="type-9cda10ac5fa3cc-31f241"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise<sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L814)

<a id="type-9cda10ac5fa3cc-c6f1aa"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L819)

<a id="type-9cda10ac5fa3cc-992479"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L947)

<a id="type-9cda10ac5fa3cc-b74497"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, int(128 / sizeof(half_t))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L951)

<a id="type-9cda10ac5fa3cc-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1216)

<a id="type-9cda10ac5fa3cc-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1220)

<a id="type-9cda10ac5fa3cc-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1234)

<a id="type-9cda10ac5fa3cc-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm75.h#L1251)

<a id="type-86cd3b0c3c0a49"></a> **`Gemm_dReLU_packed_bits_reference_op`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-86cd3b0c3c0a49-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L268)

<a id="type-c1f0c830275ce6"></a> **`Gemm_dReLU_packed_bits_reference_op`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM75_SUPPORTED)`。

<a id="type-c1f0c830275ce6-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L268)

<a id="type-33ed1322936a46"></a> **`RowMajorTensorOpMultiplicandCongruous`**。

<a id="type-33ed1322936a46-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L566)

<a id="type-a918d5cc271c8b"></a> **`RowMajorTensorOpMultiplicandCongruous`**。

<a id="type-a918d5cc271c8b-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L560)

<a id="type-1905c05c9fe66e"></a> **`RowMajorTensorOpMultiplicandCrosswise`**。

<a id="type-1905c05c9fe66e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L875)

<a id="type-7b2f9ef881d210"></a> **`RowMajorTensorOpMultiplicandCrosswise`**。

<a id="type-7b2f9ef881d210-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L867)

<a id="type-d0ffed058841b6"></a> **`TensorOpMultiplicand`**。

<a id="type-d0ffed058841b6-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L71)

<a id="type-d0ffed058841b6-7a57eb"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<kTileShapeContiguous, kTileShapeStride>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L109)

<a id="type-0c491ad77845d9"></a> **`TensorOpMultiplicand`**。

<a id="type-0c491ad77845d9-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L71)

<a id="type-0c491ad77845d9-7a57eb"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<kTileShapeContiguous, kTileShapeStride>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L109)

<a id="type-0ff59792d82d38"></a> **`TensorOpMultiplicandColumnMajorInterleaved`**。

<a id="type-0ff59792d82d38-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L976)

<a id="type-0b564cf6b62898"></a> **`TensorOpMultiplicandColumnMajorInterleaved`**。

<a id="type-0b564cf6b62898-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L968)

<a id="type-536463d1a7f36a"></a> **`TensorOpMultiplicandCongruous`**。

<a id="type-536463d1a7f36a-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L244)

<a id="type-33624a0196a317"></a> **`TensorOpMultiplicandCongruous`**。

<a id="type-33624a0196a317-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L244)

<a id="type-bc0e4fb5916d28"></a> **`TensorOpMultiplicandCongruous<32, Crosswise>`**。

<a id="type-bc0e4fb5916d28-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L347)

<a id="type-bc0e4fb5916d28-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L357)

<a id="type-7872d9cca0f6b8"></a> **`TensorOpMultiplicandCongruous<32, Crosswise>`**。

<a id="type-7872d9cca0f6b8-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L345)

<a id="type-7872d9cca0f6b8-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L355)

<a id="type-4544f9ae71f7c8"></a> **`TensorOpMultiplicandCrosswise`**。

<a id="type-4544f9ae71f7c8-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L672)

<a id="type-2d8289eb370394"></a> **`TensorOpMultiplicandCrosswise`**。

<a id="type-2d8289eb370394-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L664)

<a id="type-28e9e9edd5973e"></a> **`TensorOpMultiplicandRowMajorInterleaved`**。

<a id="type-28e9e9edd5973e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L1081)

<a id="type-695a1e39f588b0"></a> **`TensorOpMultiplicandRowMajorInterleaved`**。

<a id="type-695a1e39f588b0-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L1073)

[返回SM75 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-a39db17c2)
