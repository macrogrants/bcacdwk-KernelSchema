# SM80 gemm · 测试定义要求哪些输入（7）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-154be0bbd74ed"></a> **`SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32, 64x32x64_16x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L830)

<a id="case-259e513ea6cde"></a> **`SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32, 64x32x64_16x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L830)

<a id="case-67c9f712b5574"></a> **`SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32, 64x32x64_32x16x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L768)

<a id="case-59c3e9400271b"></a> **`SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32, 64x32x64_32x16x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L768)

<a id="case-0fd4b617c212f"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L233)

<a id="case-3a9a47d56a8e7"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L233)

<a id="case-014e52ed01ced"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-bf01881b8c3a4"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-5e87dd29e6d31"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L197)

<a id="case-03bb14698e4bb"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L197)

<a id="case-6cd8a2de2d2f0"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L53)

<a id="case-e2ff6ad634eed"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L53)

<a id="case-3c93ec12f12c3"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L305)

<a id="case-b26f6aa0aead4"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L305)

<a id="case-40ee167d51d6c"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L161)

<a id="case-a81955de75fde"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L161)

<a id="case-ede2b8590d2e7"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L215)

<a id="case-406590260070e"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L215)

<a id="case-859d57c97495a"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L71)

<a id="case-0d69aaeffd162"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L71)

<a id="case-0d54cd8fc335c"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L251)

<a id="case-09eb0a32748a1"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L251)

<a id="case-0cc90292e9fa7"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L107)

<a id="case-f6b95a1bac709"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L107)

<a id="case-6ed883fec7f8a"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L287)

<a id="case-5f0320431820d"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L287)

<a id="case-4d37d6ce2f623"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L143)

<a id="case-993ec07f98d40"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L143)

<a id="case-9050006f81bd0"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L269)

<a id="case-a80bb8933b459"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L269)

<a id="case-782eaa7c014e7"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L125)

<a id="case-1f1319a1506b0"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L125)

<a id="case-a11a2d6b2e258"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L323)

<a id="case-a25ba226895f5"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L323)

<a id="case-66ce1ba7e1010"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L179)

<a id="case-f68d38f6ae6c1"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L179)

<a id="case-d06bea2d1294f"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32_3x, 128x128x32_64x64x32`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L56)

<a id="case-9334b42dc0f3b"></a> **`SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32_3x, 128x128x32_64x64x32`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L56)

<a id="case-d1acdc57de29c"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L233)

<a id="case-18c9e64e9405c"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L233)

<a id="case-0203e44d3e3c1"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L89)

<a id="case-99468a4aa22f8"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L89)

<a id="case-62989c2dd1440"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L197)

<a id="case-d1c88715828f7"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L197)

<a id="case-a513d216cfeb7"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L53)

<a id="case-820829a25450f"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L53)

<a id="case-2e5bb9514645c"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L305)

<a id="case-53e48c5c644b9"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L305)

<a id="case-b979ccdb6b19c"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L161)

<a id="case-ca15859baf205"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L161)

<a id="case-b406e2fc2d633"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L215)

<a id="case-e8d87ca0a13ee"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L215)

<a id="case-30b27618f7a1e"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L71)

<a id="case-e7ea8c018e3b4"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L71)

<a id="case-c98301152d854"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L251)

<a id="case-0cc53605643f4"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L251)

<a id="case-dcbf38bf3b8cc"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L107)

<a id="case-6f2188572a95c"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L107)

<a id="case-5e68c2460fe0e"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L287)

<a id="case-ee93127a4bb42"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L287)

<a id="case-809d3229d41af"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L143)

<a id="case-1fcdef13f9497"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L143)

<a id="case-47e10d0816b5f"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L269)

<a id="case-7d72ffc7e2c2d"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L269)

<a id="case-96c3a552e737b"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L125)

<a id="case-207fb453b8f11"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L125)

<a id="case-1dd7f32696945"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L324)

<a id="case-93d9bf55f9ed4"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L324)

<a id="case-5a6c6ff0987f8"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L179)

<a id="case-134e700f6e128"></a> **`SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L179)

<a id="case-365441694094e"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L233)

<a id="case-13a7589d66baf"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L233)

<a id="case-c4aa61a0befcd"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-2c54c4dd5d113"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-09153f1cfe4ee"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L197)

<a id="case-899cf3d9f2497"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L197)

<a id="case-f88fb222e707d"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L53)

<a id="case-a22e32893a914"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L53)

<a id="case-8d12b3b3bfbfd"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L306)

<a id="case-7b1ae70bc687d"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L306)

<a id="case-2faf6adeeee6f"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L161)

<a id="case-3a80913b813ad"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L161)

<a id="case-6ec175c84bdea"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L215)

<a id="case-8e4992ee0183d"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L215)

<a id="case-790ec31e2c876"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L71)

<a id="case-7a21e4105db37"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L71)

<a id="case-b2e78276d681d"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L252)

<a id="case-95784d009e137"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L252)

<a id="case-e4b49cbfdf7e0"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L107)

<a id="case-bb84ec75761ff"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L107)

<a id="case-a199c6d1dc497"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L288)

<a id="case-93d82cbfc11ea"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L288)

<a id="case-e1490f4715e59"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L143)

<a id="case-cac9cb3562162"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L143)

<a id="case-1411ee8d4dced"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L270)

<a id="case-3a9a276b9cc81"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L270)

<a id="case-ebf8ce8df36fe"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L125)

<a id="case-83efb0627938b"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L125)

<a id="case-7954605839eeb"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L324)

<a id="case-8d856b06bebe4"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L324)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
