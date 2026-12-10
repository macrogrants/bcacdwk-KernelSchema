# SM80 gemm · 测试定义要求哪些输入（5）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-a1e7c6c47d406"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L71)

<a id="case-b19cd8aa31aff"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L71)

<a id="case-dd951be2e1f0d"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L252)

<a id="case-94f90bcd441c6"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L252)

<a id="case-77fb72ec32054"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L108)

<a id="case-a69c34fc2167b"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L108)

<a id="case-95765e98e9364"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L288)

<a id="case-ec798b80395e1"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L288)

<a id="case-01ebc9efceab9"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L144)

<a id="case-8113660d8e714"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L144)

<a id="case-df4bb0ba47ec4"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L270)

<a id="case-d0f4a5345d2ad"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L270)

<a id="case-099b5285ad783"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L126)

<a id="case-84169427f70b8"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L126)

<a id="case-a7e342248e788"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L324)

<a id="case-d47ce29538dde"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L324)

<a id="case-82ea08971ac60"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L180)

<a id="case-c8ddc22621bda"></a> **`SM80_Device_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sm80.cu#L180)

<a id="case-448ece498ca56"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L233)

<a id="case-5eeb1fbc2641e"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L233)

<a id="case-87e82c35f5aa0"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L89)

<a id="case-4fee23988ce71"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L89)

<a id="case-772c93cecc5ed"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L197)

<a id="case-87ebe1f4e8c2b"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L197)

<a id="case-d2187e6acd57f"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L53)

<a id="case-070f9263341d8"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L53)

<a id="case-e42bedfaf0d50"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L305)

<a id="case-e304fa1f854c4"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L305)

<a id="case-feeb220eab5ad"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L161)

<a id="case-280731b7f9fd4"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L161)

<a id="case-a8e35ba0426f9"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L215)

<a id="case-e1489ee152dff"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L215)

<a id="case-abed8b8dab8b1"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L71)

<a id="case-df063ca7b0f9e"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L71)

<a id="case-e4f8f74432354"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L251)

<a id="case-fcdeb074f9ecc"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L251)

<a id="case-583f3f142963e"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L107)

<a id="case-3b3689f0dd287"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L107)

<a id="case-3e9b3c28274bc"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L287)

<a id="case-d79279ea9a70c"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L287)

<a id="case-c34ff93d90c9e"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L143)

<a id="case-6fa18f0e76e3f"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L143)

<a id="case-8b652e030f8aa"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L269)

<a id="case-4c5143dd41372"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L269)

<a id="case-bd3a39f50b557"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L125)

<a id="case-dd4e016157ecc"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L125)

<a id="case-52c39d21c2803"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L323)

<a id="case-c5ed88598f322"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L323)

<a id="case-0edeb5a5353e7"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L179)

<a id="case-7b7b15d01b69d"></a> **`SM80_Device_Gemm_f16n_f16n_f32n_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_tensor_op_f32_sm80.cu#L179)

<a id="case-f16d61bfa3870"></a> **`SM80_Device_Gemm_f16n_f16n_f32t_tensor_op_f32_3x, 128x128x32_64x64x32`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L96)

<a id="case-e1d1a867bcc73"></a> **`SM80_Device_Gemm_f16n_f16n_f32t_tensor_op_f32_3x, 128x128x32_64x64x32`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L96)

<a id="case-57e4eab93066e"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L234)

<a id="case-8afc6c5ef616b"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L234)

<a id="case-9ed8f84d50286"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L89)

<a id="case-dd1976b4b5e73"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L89)

<a id="case-6e0a2c62d5e65"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x256x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L198)

<a id="case-7547f6ac68f94"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x256x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L198)

<a id="case-8f5384de26a86"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L53)

<a id="case-79e706874eaf7"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L53)

<a id="case-3ed5fc8fe793d"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x32_64x32x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L306)

<a id="case-c9ea147e66413"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x32_64x32x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L306)

<a id="case-846d8f02ec643"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x64_64x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L162)

<a id="case-0d17f352d7b8a"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x64_64x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L162)

<a id="case-a728c55d38a35"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L216)

<a id="case-761c948e66cee"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L216)

<a id="case-f11dd631c135c"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L71)

<a id="case-439c5778e8143"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L71)

<a id="case-9653b3ccfcb29"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L252)

<a id="case-aff3221dc50c1"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L252)

<a id="case-b18bddbec6e5b"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L107)

<a id="case-b5a821aeb8922"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L107)

<a id="case-b261a8fee4d94"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L288)

<a id="case-5a062ff7b6398"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L288)

<a id="case-4cd652d80e627"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L143)

<a id="case-3ddb4c8f0c917"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L143)

<a id="case-a6e8693cf0713"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x256x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L270)

<a id="case-df12f8fa5ffc2"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x256x32_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L270)

<a id="case-e11854da0ea88"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L125)

<a id="case-c71bc28ad3559"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L125)

<a id="case-aaa6537e0cc29"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x32_32x32x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L324)

<a id="case-f1a673fccf801"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x32_32x32x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L324)

<a id="case-8b086cbfbf9c2"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L180)

<a id="case-413200034bb7e"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L180)

<a id="case-31b3a8a3a8b47"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16_sliced_k, 128x64x64_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_slicedk_sm80.cu#L55)

<a id="case-2b0e2c7e2fcfa"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16_sliced_k, 128x64x64_64x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_slicedk_sm80.cu#L55)

<a id="case-3e6866345b3ca"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 128x16x64_32x16x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L265)

<a id="case-ce06484dda51f"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 128x16x64_32x16x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L265)

<a id="case-9fdd2654884c3"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 128x32x32_32x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L114)

<a id="case-f8ce6f9a25db4"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 128x32x32_32x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L114)

<a id="case-811e3f7a144e4"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 128x32x64_32x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L190)

<a id="case-2a52efa6e96c6"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 128x32x64_32x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L190)

<a id="case-14e351d33a140"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 16x128x64_16x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L227)

<a id="case-9fbd3b09ac504"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 16x128x64_16x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L227)

<a id="case-fde93c35cf1c0"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 16x256x64_16x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L246)

<a id="case-5b4f5145dca5b"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 16x256x64_16x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L246)

<a id="case-a055b1098e99a"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 256x16x64_64x16x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L284)

<a id="case-52c09f680061e"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 256x16x64_64x16x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L284)

<a id="case-43ddcf31138a1"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 256x32x32_64x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L133)

<a id="case-34bf899f8b785"></a> **`SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32, 256x32x32_64x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L133)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
