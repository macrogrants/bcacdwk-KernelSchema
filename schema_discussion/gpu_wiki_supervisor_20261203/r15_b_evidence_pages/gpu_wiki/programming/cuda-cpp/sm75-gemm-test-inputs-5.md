# SM75 gemm · 测试定义要求哪些输入（5）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-82d3af28edba9"></a> **`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 256x128x64_64x64x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L224)

<a id="case-4ee96333d67c0"></a> **`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 32x64x64_16x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L54)

<a id="case-12503c7f20cb0"></a> **`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 32x64x64_16x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L54)

<a id="case-1a3ce7ffbd6e2"></a> **`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 64x128x64_32x64x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L156)

<a id="case-4fcdd96aefce0"></a> **`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 64x128x64_32x64x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L156)

<a id="case-4c9df86e1bec3"></a> **`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 64x64x64_32x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L88)

<a id="case-ef6a518a68b86"></a> **`SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32, 64x64x64_32x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L88)

<a id="case-6f4b507d4d594"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 128x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L118)

<a id="case-8924b8dd109ca"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 128x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L118)

<a id="case-e9c8c7db49d88"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 128x256x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L54)

<a id="case-ef4338a53e5a1"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 128x256x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L54)

<a id="case-53ecbeaa04ea9"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 128x64x64_64x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L182)

<a id="case-543c98ca8d5c3"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 128x64x64_64x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L182)

<a id="case-c54cc1f96a92b"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 256x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L86)

<a id="case-7e0983324e228"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 256x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L86)

<a id="case-686c6813c1ebe"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 64x128x64_32x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L150)

<a id="case-fa4dc51bc1155"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 64x128x64_32x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L150)

<a id="case-c23559f2606ce"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 64x64x64_32x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L214)

<a id="case-6f5c68e55f02c"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_tensor_op_s32, 64x64x64_32x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm75.cu#L214)

<a id="case-83a14babfec4f"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 128x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L118)

<a id="case-17134ac32f093"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 128x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L118)

<a id="case-1983ebda830ce"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 128x256x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L54)

<a id="case-7d45bf4563088"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 128x256x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L54)

<a id="case-f98a513a22b99"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 128x64x64_64x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L182)

<a id="case-d8e916a9771fc"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 128x64x64_64x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L182)

<a id="case-588b30d801496"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 256x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L86)

<a id="case-3500d1a8b4dcd"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 256x128x64_64x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L86)

<a id="case-23a6782841beb"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x128x64_32x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L150)

<a id="case-223f8448f1a46"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x128x64_32x64x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L150)

<a id="case-43296b1aa4fc2"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x64x64_32x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L214)

<a id="case-8e4a17f1a9bc7"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x64x64_32x32x64`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm75.cu#L214)

<a id="case-7ef5b39d6dc31"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x32x64_32x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L475)

<a id="case-32a45829dbdbb"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x32x64_32x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L475)

<a id="case-fbb3b312d6332"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x32x64_64x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L411)

<a id="case-183d825f0eae6"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 128x32x64_64x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L411)

<a id="case-409476a9a8669"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x32x64_64x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L507)

<a id="case-db22d6364bd2d"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 256x32x64_64x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L507)

<a id="case-64c77b0ce1d26"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x128x64_16x64x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L251)

<a id="case-352149be123c5"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x128x64_16x64x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L251)

<a id="case-1f2781f3251f5"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x128x64_32x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L315)

<a id="case-5d3e190313144"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x128x64_32x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L315)

<a id="case-547da4a1375e4"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x256x64_32x64x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L347)

<a id="case-672a36f60c2e0"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x256x64_32x64x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L347)

<a id="case-56e2ad91fa97e"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x32x64_16x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L187)

<a id="case-509b3dcdba7cc"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x32x64_16x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L187)

<a id="case-bceb74b5623d9"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x64x64_16x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L219)

<a id="case-fe9a25c8452ca"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x64x64_16x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L219)

<a id="case-fbd3feaefb145"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x64x64_32x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L283)

<a id="case-349f88e468c66"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 32x64x64_32x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L283)

<a id="case-295b3e9bd0f45"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x32x64_16x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L443)

<a id="case-b0afb5be28ae2"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x32x64_16x32x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L443)

<a id="case-c0b2b042a0bae"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x32x64_32x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L379)

<a id="case-f91995b27b42c"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_tensor_op_s32, 64x32x64_32x16x64`**。输出元素 `int8_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_tensor_op_s32_sm75.cu#L379)

<a id="case-6765753e4e38c"></a> **`SM75_gemm_threadblock_congruous, tensor_op_128x128x32_64x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L140)

<a id="case-ec7df62341e1c"></a> **`SM75_gemm_threadblock_congruous, tensor_op_128x128x32_64x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L140)

<a id="case-50c652d403030"></a> **`SM75_gemm_threadblock_congruous, tensor_op_128x64x32_64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L74)

<a id="case-b9c95d466d8e0"></a> **`SM75_gemm_threadblock_congruous, tensor_op_128x64x32_64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L74)

<a id="case-9bfd874205d2b"></a> **`SM75_gemm_threadblock_congruous, tensor_op_64x128x32_32x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L107)

<a id="case-4cd409087fea0"></a> **`SM75_gemm_threadblock_congruous, tensor_op_64x128x32_32x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L107)

<a id="case-6231b39d0d126"></a> **`SM75_gemm_threadblock_congruous, tensor_op_64x64x32_64x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L41)

<a id="case-6ccc954614597"></a> **`SM75_gemm_threadblock_congruous, tensor_op_64x64x32_64x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L41)

<a id="case-6327f2a13ce9a"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x128_64x64x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×64×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1408)

<a id="case-f4b4bd49b66ff"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x128_64x64x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×64×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1408)

<a id="case-016bf573a8ee0"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x32_64x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L472)

<a id="case-b9d6c9a020a9a"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x32_64x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L472)

<a id="case-984d99a23ed75"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x512_64x64x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×64×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2027)

<a id="case-77a91d8250de1"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x512_64x64x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×64×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L2027)

<a id="case-dbf9d5eb0575c"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x64_64x64x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×64×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1086)

<a id="case-8b44d3b680c64"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x128x64_64x64x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×64×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1086)

<a id="case-ee3ce1667b8eb"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x128_64x32x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×32×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1344)

<a id="case-9600f3538c79c"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x128_64x32x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×32×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1344)

<a id="case-82e6e230bde5e"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x32_64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L406)

<a id="case-df6f95337c4b3"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x32_64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L406)

<a id="case-9808026c21dc0"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x512_64x32x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×32×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1961)

<a id="case-0baa9c9d55284"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x512_64x32x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×32×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1961)

<a id="case-fb39e9e5888a7"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x64_64x32x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×32×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1022)

<a id="case-987748dfc609f"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_128x64x64_64x32x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 64×32×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1022)

<a id="case-2d41dde76631a"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x128_16x16x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×16×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1216)

<a id="case-3012cdc6846c3"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x128_16x16x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×16×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1216)

<a id="case-fee6df7aa0d92"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x32_16x16x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×32×32；warp tile 16×16×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L274)

<a id="case-a098f87bed923"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x32_16x16x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×32×32；warp tile 16×16×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L274)

<a id="case-6b34a4896167e"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x512_16x16x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×16×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1829)

<a id="case-8e3028b55b1fd"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x512_16x16x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×16×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1829)

<a id="case-f1c3e3d605e7e"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x64_16x16x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×16×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L894)

<a id="case-80318194e2da8"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x32x64_16x16x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×16×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L894)

<a id="case-89ede2f9a197d"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x128_16x32x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×32×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1280)

<a id="case-b5fbe247c19e8"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x128_16x32x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×32×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1280)

<a id="case-c10508b5b363e"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x32_16x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×64×32；warp tile 16×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L307)

<a id="case-02277697a1165"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x32_16x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×64×32；warp tile 16×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L307)

<a id="case-e6c6df3802107"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x512_16x32x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×32×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1895)

<a id="case-649ed1e138542"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x512_16x32x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×32×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1895)

<a id="case-876024d643683"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x64_16x32x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×32×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L958)

<a id="case-ff7f7a7c76aad"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_32x64x64_16x32x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 16×32×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L958)

<a id="case-6f13f47160c3b"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_64x128x128_32x64x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 32×64×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1376)

<a id="case-08ab61092d388"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_64x128x128_32x64x128_8x8x32`**。A 元素 `uint4b_t`；A 的存储布局 行主序；B 元素 `uint4b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 32×64×128；单条指令形状 8×8×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1376)

<a id="case-281fee012004a"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_64x128x32_32x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L439)

<a id="case-75d3a3e6dadee"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_64x128x32_32x64x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L439)

<a id="case-5e7a709bab199"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_64x128x512_32x64x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 32×64×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1994)

<a id="case-dd0bb2ab180d8"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_64x128x512_32x64x512_8x8x128`**。A 元素 `uint1b_t`；A 的存储布局 行主序；B 元素 `uint1b_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 32×64×512；单条指令形状 8×8×128。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1994)

<a id="case-3a39f0c4296db"></a> **`SM75_gemm_threadblock_crosswise, tensor_op_64x128x64_32x64x64_8x8x16`**。A 元素 `uint8_t`；A 的存储布局 行主序；B 元素 `uint8_t`；B 的存储布局 列主序；C 元素 `int32_t`；C 的存储布局 列主序；warp tile 32×64×64；单条指令形状 8×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm75.cu#L1054)

[返回SM75 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-78eaabd46)
