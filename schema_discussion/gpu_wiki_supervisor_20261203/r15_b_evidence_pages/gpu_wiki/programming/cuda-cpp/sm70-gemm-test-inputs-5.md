# SM70 gemm · 测试定义要求哪些输入（5）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-ee096003dc966"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L87)

<a id="case-02cf9a7211ca6"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L87)

<a id="case-cf0da944f086f"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x64x32_32x32x32_16x16x16`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L306)

<a id="case-861f67312b1d0"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x64x32_32x32x32_16x16x16`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L306)

<a id="case-70ed06372a6e9"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x64x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L56)

<a id="case-dd2b3414fa283"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16, 64x64x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L56)

<a id="case-460191bc5046c"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L149)

<a id="case-4c18f427f50e3"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L149)

<a id="case-9c36ba24f740a"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x256x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L180)

<a id="case-3a4bfe30ec416"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x256x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L180)

<a id="case-437767285d50d"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x64x32_64x32x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L242)

<a id="case-407963055a31f"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x64x32_64x32x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L242)

<a id="case-c39be6c75b010"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x64x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L118)

<a id="case-4a4f11832fea2"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 128x64x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L118)

<a id="case-f600cd01df5aa"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 256x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L211)

<a id="case-c75f0c2e00ffb"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 256x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L211)

<a id="case-16adfaeabc4c7"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x128x32_32x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L273)

<a id="case-66bec56940132"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x128x32_32x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L273)

<a id="case-b4ff97ef7b1f3"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L87)

<a id="case-895e76dbdd12f"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x128x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L87)

<a id="case-faf493bc75a4e"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_32x32x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L305)

<a id="case-13f040038b038"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_32x32x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L305)

<a id="case-64829c2cc02d3"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L56)

<a id="case-d62ce69569f46"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_64x64x32_16x16x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L56)

<a id="case-852f45ae0a389"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_64x64x32_32x8x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L339)

<a id="case-82c3983e619ae"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_64x64x32_32x8x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L339)

<a id="case-c547a80ecde48"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_64x64x32_8x32x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L373)

<a id="case-38803ec319f44"></a> **`SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32, 64x64x32_64x64x32_8x32x16`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L373)

<a id="case-6279776afa192"></a> **`SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32, 128x128x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L57)

<a id="case-7d30cdda11412"></a> **`SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32, 128x128x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L57)

<a id="case-b19987b286b15"></a> **`SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32, 128x128x32_64x64x32_32x8x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L90)

<a id="case-4be2f01050ec2"></a> **`SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32, 128x128x32_64x64x32_32x8x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L90)

<a id="case-7580bb5efca48"></a> **`SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32, 128x128x32_64x64x32_8x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L124)

<a id="case-0285da12ad5a0"></a> **`SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32, 128x128x32_64x64x32_8x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L124)

<a id="case-49e6e38ddb4bf"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L117)

<a id="case-278a63fefac8c"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L117)

<a id="case-fae3a73f8e5d7"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L55)

<a id="case-06f3934589702"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L55)

<a id="case-35f82d468ad87"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L179)

<a id="case-10f0464ccefa6"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L179)

<a id="case-a028b514ff33f"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L86)

<a id="case-a886fcbf8bd9e"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L86)

<a id="case-a41355d3561cc"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L148)

<a id="case-4b05c69f40669"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L148)

<a id="case-edfa5324aba4b"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L210)

<a id="case-34757b3ba3763"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L210)

<a id="case-01c4211dcf291"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x128x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L88)

<a id="case-bffe06504903f"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x128x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L88)

<a id="case-9397948c3b0c3"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x128x32_64x64x32_32x8x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L278)

<a id="case-340f309cf9580"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x128x32_64x64x32_32x8x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L278)

<a id="case-8cd70b342ccc8"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x128x32_64x64x32_8x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L312)

<a id="case-e59a0ca65c47e"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x128x32_64x64x32_8x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L312)

<a id="case-f3e5fdd27cf13"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x256x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L119)

<a id="case-d968640804157"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x256x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L119)

<a id="case-47b391f7fcd6b"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x64x32_64x32x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L181)

<a id="case-9be8876bc6739"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 128x64x32_64x32x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L181)

<a id="case-cca65f2508f1a"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 256x128x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L150)

<a id="case-f849e2a7220b6"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 256x128x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L150)

<a id="case-bf24629fdb66b"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 64x128x32_64x32x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L212)

<a id="case-0b2c0bd73898d"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 64x128x32_64x32x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L212)

<a id="case-bacb05f1b8878"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 64x64x32_32x32x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L243)

<a id="case-64b387b148c9d"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 64x64x32_32x32x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L243)

<a id="case-d14b57c76b98a"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 64x64x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L57)

<a id="case-73732000df76e"></a> **`SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32, 64x64x32_64x64x32_16x16x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L57)

<a id="case-ab56f971e8892"></a> **`SM70_gemm_threadblock_congruous, tensor_op_128x128x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L74)

<a id="case-aa2920765c5f1"></a> **`SM70_gemm_threadblock_congruous, tensor_op_128x128x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L74)

<a id="case-f4bf99008b51f"></a> **`SM70_gemm_threadblock_congruous, tensor_op_128x64x32_64x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L140)

<a id="case-f941b0c06d714"></a> **`SM70_gemm_threadblock_congruous, tensor_op_128x64x32_64x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L140)

<a id="case-084176733b90b"></a> **`SM70_gemm_threadblock_congruous, tensor_op_128x64x64_64x32x64_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×32×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L173)

<a id="case-8078b112fe68f"></a> **`SM70_gemm_threadblock_congruous, tensor_op_128x64x64_64x32x64_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×32×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L173)

<a id="case-2da9c98e4fe3c"></a> **`SM70_gemm_threadblock_congruous, tensor_op_256x128x32_32x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 256×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L238)

<a id="case-8362f71f67f6a"></a> **`SM70_gemm_threadblock_congruous, tensor_op_256x128x32_32x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 256×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L238)

<a id="case-f4c4e5c69bc12"></a> **`SM70_gemm_threadblock_congruous, tensor_op_64x128x32_32x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L205)

<a id="case-ed6f1081b6f49"></a> **`SM70_gemm_threadblock_congruous, tensor_op_64x128x32_32x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L205)

<a id="case-c3bb3e3160177"></a> **`SM70_gemm_threadblock_congruous, tensor_op_64x64x32_32x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 32×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L107)

<a id="case-78fe7a1da6fb9"></a> **`SM70_gemm_threadblock_congruous, tensor_op_64x64x32_32x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 32×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L107)

<a id="case-0711f8a6322c1"></a> **`SM70_gemm_threadblock_congruous, tensor_op_64x64x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L41)

<a id="case-6965b41658d49"></a> **`SM70_gemm_threadblock_congruous, tensor_op_64x64x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L41)

<a id="case-ab1584be54206"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_128x128x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L303)

<a id="case-1cc1f7d933aa5"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_128x128x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L303)

<a id="case-9f1f4999ede9a"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_128x64x32_64x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L402)

<a id="case-384dbf8d6babb"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_128x64x32_64x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 128×64×32；warp tile 64×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L402)

<a id="case-ba4fd71b156a9"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_128x64x64_64x32x64_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×32×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L435)

<a id="case-90d09da77cae2"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_128x64x64_64x32x64_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×64；warp tile 64×32×64。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L435)

<a id="case-c4ed02121e588"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_256x128x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 256×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L336)

<a id="case-c7354eea82edc"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_256x128x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 256×128×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L336)

<a id="case-cfbac46dc7ef5"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_64x128x32_32x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L467)

<a id="case-4d64b15a1f288"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_64x128x32_32x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×128×32；warp tile 32×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L467)

<a id="case-9bb25406fef77"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_64x64x32_32x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 32×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L369)

<a id="case-f0404ec5b6b10"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_64x64x32_32x32x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 32×32×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L369)

<a id="case-693bd53927705"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_64x64x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L271)

<a id="case-a6a9195a8545e"></a> **`SM70_gemm_threadblock_crosswise, tensor_op_64x64x32_64x64x32_8x8x4`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 列主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L271)

<a id="case-dd5d3cf8777c8"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L82)

<a id="case-01cd2c02011c6"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 128x128x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L82)

<a id="case-375fa1d777175"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L47)

<a id="case-28a4b1d3874d8"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_16x16x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 16×16×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L47)

<a id="case-15bd5de4613e1"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L157)

<a id="case-404b6553f9360"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_32x8x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 32×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L157)

<a id="case-fd93bc064d43f"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L196)

<a id="case-66e0cdac9ddf6"></a> **`SM70_gemm_threadblock_singlestage_wmma_tensor_op_row_col_row_f16, 64x64x32_64x64x32_8x32x16`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `half_t`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 64×64×32；单条指令形状 8×32×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L196)

[返回SM70 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-6239a5767)
