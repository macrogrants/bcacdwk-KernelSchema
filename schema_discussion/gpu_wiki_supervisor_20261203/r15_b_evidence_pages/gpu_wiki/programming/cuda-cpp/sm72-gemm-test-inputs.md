# SM72 gemm · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-932f594c8fc6d"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-d023b26e146d9"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-9160b6c839983"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L87)

<a id="case-187a3545e427f"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L87)

<a id="case-f1c64a2f03bbc"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L121)

<a id="case-ea08d05ea97a3"></a> **`SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L121)

<a id="case-94801332c097c"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-6da0afc99a81f"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-09ce3c3b898ea"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L88)

<a id="case-7a7f83de72a43"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L88)

<a id="case-7c0c994f2d391"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L122)

<a id="case-70aa11a79366b"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L122)

<a id="case-82348e66301c5"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L156)

<a id="case-87e15e9ea7b20"></a> **`SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L156)

<a id="case-84d444537b010"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-c505745fe1d15"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-fcf91e74ca804"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L85)

<a id="case-cdc8a3f87b3c1"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L85)

<a id="case-17c678b32e4a7"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L117)

<a id="case-e7190b4acd59f"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L117)

<a id="case-c11202b740f94"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L149)

<a id="case-ef0637c6d7e9c"></a> **`SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L149)

<a id="case-d7e3cdd97ccd5"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-9c11a50bdde7d"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-cacd4fd23a84a"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L86)

<a id="case-e9ee0bba07871"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L86)

<a id="case-aba4841b6bc95"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L118)

<a id="case-b6c55ea128914"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L118)

<a id="case-4723053da679e"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L150)

<a id="case-351c7ee3f4786"></a> **`SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L150)

<a id="case-2820591246e28"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-e57332473ced1"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 128x128x32_64x64x32_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L56)

<a id="case-c34ade4e7fc73"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L87)

<a id="case-aa70be3fb04c6"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 64x128x64_32x32x64_16x16x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L87)

<a id="case-19b52df86db1f"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L121)

<a id="case-0fbf4cbbd13cf"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_32x8x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L121)

<a id="case-ae3b4658aafdc"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L155)

<a id="case-beac0a9b6e931"></a> **`SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32, 64x128x64_32x64x64_8x32x16`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L155)

<a id="case-792380129efe9"></a> **`SM75_warp_wmma_row_col_s8, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `int8_t`；B 元素 `int8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm72.cu#L60)

<a id="case-6a1a7e3bc2966"></a> **`SM75_warp_wmma_row_col_s8, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `int8_t`；B 元素 `int8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm72.cu#L60)

<a id="case-179fa5cae9213"></a> **`SM75_warp_wmma_row_col_s8, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `int8_t`；B 元素 `int8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm72.cu#L81)

<a id="case-8b5e491505baa"></a> **`SM75_warp_wmma_row_col_s8, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `int8_t`；B 元素 `int8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm72.cu#L81)

<a id="case-212c297836a31"></a> **`SM75_warp_wmma_row_col_s8, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `int8_t`；B 元素 `int8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm72.cu#L102)

<a id="case-70e4a3ba47060"></a> **`SM75_warp_wmma_row_col_s8, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `int8_t`；B 元素 `int8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm72.cu#L102)

<a id="case-c05e58cd82c01"></a> **`SM75_warp_wmma_row_col_u8, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `uint8_t`；B 元素 `uint8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm72.cu#L123)

<a id="case-9786015679346"></a> **`SM75_warp_wmma_row_col_u8, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `uint8_t`；B 元素 `uint8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm72.cu#L123)

<a id="case-eb402d8bf51b8"></a> **`SM75_warp_wmma_row_col_u8, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `uint8_t`；B 元素 `uint8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm72.cu#L144)

<a id="case-03cca2be1f724"></a> **`SM75_warp_wmma_row_col_u8, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `uint8_t`；B 元素 `uint8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm72.cu#L144)

<a id="case-07dea7af2ce19"></a> **`SM75_warp_wmma_row_col_u8, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `uint8_t`；B 元素 `uint8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm72.cu#L165)

<a id="case-37b7b4be9496b"></a> **`SM75_warp_wmma_row_col_u8, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `uint8_t`；B 元素 `uint8_t`；C 元素 `int32_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm72.cu#L165)

[返回SM72 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-5c08c1030)
