# SM70 epilogue · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-a9a49ca4b6ad4"></a> **`SM70_Epilogue_threadblock_epilogue, f16_wmma_tensor_op_64x128_64x64x16`**。输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×128×16；warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `ElementAccumulator`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L125)

<a id="case-5fe8984498491"></a> **`SM70_Epilogue_threadblock_epilogue, f16_wmma_tensor_op_64x128_64x64x16`**。输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×128×16；warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `ElementAccumulator`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L125)

<a id="case-1bc0d74deb9d7"></a> **`SM70_Epilogue_threadblock_epilogue, f16_wmma_tensor_op_64x64_64x64x16`**。输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×64×16；warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `ElementAccumulator`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L59)

<a id="case-acedcbb265f03"></a> **`SM70_Epilogue_threadblock_epilogue, f16_wmma_tensor_op_64x64_64x64x16`**。输出元素 `half_t`；累加元素 `half_t`；计算元素 `half_t`；形状 64×64×16；warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `ElementAccumulator`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L59)

<a id="case-fbead8fd04248"></a> **`SM70_Epilogue_threadblock_epilogue, f32_wmma_tensor_op_64x64_64x64x16`**。输出元素 `float`；累加元素 `float`；计算元素 `half_t`；形状 64×64×16；warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `ElementAccumulator`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L196)

<a id="case-c679155cac864"></a> **`SM70_Epilogue_threadblock_epilogue, f32_wmma_tensor_op_64x64_64x64x16`**。输出元素 `float`；累加元素 `float`；计算元素 `half_t`；形状 64×64×16；warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `ElementAccumulator`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L196)

[返回SM70 epilogue 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-6239a5767)
