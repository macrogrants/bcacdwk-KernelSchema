# SM60 epilogue · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-d40c5c8a01ab6"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_128x128_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 128×128×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L273)

<a id="case-a23f1f4e0747c"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_128x128_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 128×128×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L273)

<a id="case-442d6155b216e"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_128x256_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 128×256×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L345)

<a id="case-0552a2d2cac9a"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_128x256_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 128×256×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L345)

<a id="case-924c6bb06deb4"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_256x128_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 256×128×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L417)

<a id="case-b33c5e213a772"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_256x128_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 256×128×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L417)

<a id="case-d94a8597632a5"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_32x64_32x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 32×64×8；warp tile 32×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L57)

<a id="case-f24988368f533"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_32x64_32x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 32×64×8；warp tile 32×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L57)

<a id="case-30149e64b028f"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_64x128_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×128×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L201)

<a id="case-1e50a9c3c6d11"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_64x128_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×128×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L201)

<a id="case-2c1a0eb53b934"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_64x64_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×64×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L129)

<a id="case-ad30ccb11d7a2"></a> **`SM60_Epilogue_threadblock_epilogue, simt_f16_64x64_64x64x8`**。元素类型 `half_t`；输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×64×8；warp tile 64×64×8；C 元素 `ElementAccumulator`；A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 行主序；输出元素 `Element`；累加元素 `Element`；计算元素 `Element`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L129)

[返回SM60 epilogue 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-49ed1280a)
