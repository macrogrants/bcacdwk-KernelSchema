# SM120 · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3e84ba9c3d146"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L82)

<a id="rule-645e038e32330"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L157)

<a id="rule-b6f5eaecea17c"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L233)

<a id="rule-1ac2244bcca97"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L308)

<a id="rule-cc6e767d5de9e"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L82)

<a id="rule-6b8b5bdfc4d54"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L157)

<a id="rule-6643aff7b42d2"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L233)

<a id="rule-932c21877f7d7"></a> `sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInputA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L308)

<a id="rule-74870c3edf42c"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L81)

<a id="rule-91f8ee6baef36"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L155)

<a id="rule-d679cd50cf66b"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L230)

<a id="rule-0d5975e9b703b"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L304)

<a id="rule-1819c06dee9ff"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L81)

<a id="rule-a8a38416ad7fc"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L153)

<a id="rule-4c5193a5a4bcf"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L226)

<a id="rule-0f5ee5ba53928"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L301)

<a id="rule-750f41858d069"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L375)

<a id="rule-f1dba1abc0af5"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L81)

<a id="rule-15da3a0247cdb"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L155)

<a id="rule-84f77432dba28"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L230)

<a id="rule-7398c577e680a"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。A 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L304)

<a id="rule-93a624c3e3f43"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L71)

<a id="rule-9f2a5365632e1"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L122)

<a id="rule-7b98792ba004e"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L173)

<a id="rule-29666fad1f6bf"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L224)

<a id="rule-2561af369494f"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L71)

<a id="rule-8226c117e7fee"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L122)

<a id="rule-5626a28ba5bbe"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L173)

<a id="rule-1e05747e0f67f"></a> `sm120_gemm_f4_f4_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L224)

<a id="rule-8df4c5605bfdf"></a> `sm120_gemm_f4_f4_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L71)

<a id="rule-9c3b6b9cf8b9c"></a> `sm120_gemm_f4_f4_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L71)

<a id="rule-9897f7b8f14b0"></a> `sm120_gemm_f4_f6_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L71)

<a id="rule-1399c1baa9a9a"></a> `sm120_gemm_f4_f6_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L122)

<a id="rule-32d953a9bfd8b"></a> `sm120_gemm_f4_f6_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L71)

<a id="rule-458d98e7fca55"></a> `sm120_gemm_f4_f6_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L122)

<a id="rule-ac8a5cc141aa4"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L73)

<a id="rule-3681b6eb5c71e"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L126)

<a id="rule-d9ea3a7f29c4a"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L73)

<a id="rule-a8b74c6844c57"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L126)

<a id="rule-bf122904ec58b"></a> `sm120_gemm_f4_f6_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L71)

<a id="rule-b02138ca1d35f"></a> `sm120_gemm_f4_f6_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L122)

<a id="rule-4a1db72845780"></a> `sm120_gemm_f4_f6_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L71)

<a id="rule-cc4882ffe1afa"></a> `sm120_gemm_f4_f6_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L122)

<a id="rule-dc24b6e433779"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L73)

<a id="rule-4bf999680d9ab"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L126)

<a id="rule-5ce096850737c"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L73)

<a id="rule-b825613acdf91"></a> `sm120_gemm_f4_f6_f32_tensor_op_narrow_output`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L126)

<a id="rule-577244dbf72c8"></a> `sm120_gemm_f4_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L71)

<a id="rule-018d6a1bf733b"></a> `sm120_gemm_f4_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L122)

<a id="rule-6528147d6d5f6"></a> `sm120_gemm_f4_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L71)

<a id="rule-9538a55c5596e"></a> `sm120_gemm_f4_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L122)

<a id="rule-0ef1f2abbd104"></a> `sm120_gemm_f4_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L71)

<a id="rule-a92fc3a4afb68"></a> `sm120_gemm_f4_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L122)

<a id="rule-bc46d86b37fdf"></a> `sm120_gemm_f4_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L71)

<a id="rule-20edde5c80c85"></a> `sm120_gemm_f4_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L122)

<a id="rule-7ab25a3690a7a"></a> `sm120_gemm_f6_f6_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L71)

<a id="rule-fbee9cc4c07bb"></a> `sm120_gemm_f6_f6_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L71)

<a id="rule-1a81d3d70dcfa"></a> `sm120_gemm_f6_f6_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L71)

<a id="rule-c66bd9b9be7fb"></a> `sm120_gemm_f6_f6_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L71)

<a id="rule-9ca406fc62c3e"></a> `sm120_gemm_f6_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L71)

<a id="rule-7b9214db28275"></a> `sm120_gemm_f6_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L122)

<a id="rule-20296d65e7a29"></a> `sm120_gemm_f6_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L71)

<a id="rule-3a55f1e1a6233"></a> `sm120_gemm_f6_f8_f16_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L122)

<a id="rule-bfdd12df63a41"></a> `sm120_gemm_f6_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L71)

<a id="rule-6a34ecdf25425"></a> `sm120_gemm_f6_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L122)

<a id="rule-77349ec3a714b"></a> `sm120_gemm_f6_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L71)

<a id="rule-6e5d9a7652e4f"></a> `sm120_gemm_f6_f8_f32_tensor_op`。A 以元素计的对齐数等于 8 除以 `ElementA` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L122)

<a id="rule-3a8658d505429"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L82)

<a id="rule-036d9de59985f"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L156)

<a id="rule-99473575588fe"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L231)

<a id="rule-54a0c39572a03"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L305)

<a id="rule-14692b1659e61"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L82)

<a id="rule-2ee7d4391d0fa"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L154)

<a id="rule-b8d2ab6bb6362"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L227)

<a id="rule-de087f3a015ce"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L302)

<a id="rule-a0f9ec8c29d2c"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L376)

<a id="rule-5016f30fde7ca"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L82)

<a id="rule-1f4924cf91e9c"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L156)

<a id="rule-31c30bc15b572"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L231)

<a id="rule-e16a5a492db8b"></a> `sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion`。B 以元素计的对齐数等于 128 除以 `ElementInput` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L305)

<a id="rule-679fa12bca524"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L72)

<a id="rule-d35f4c1fbd34c"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L123)

<a id="rule-77f43980c0ae8"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L174)

<a id="rule-90245cba883eb"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L225)

<a id="rule-da79286a39416"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L72)

<a id="rule-d7fbbc37ac33a"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L123)

<a id="rule-2d36bfd5ea9fc"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L174)

<a id="rule-b76ba8bb81e04"></a> `sm120_gemm_f4_f4_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L225)

<a id="rule-81d67f99a2403"></a> `sm120_gemm_f4_f4_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L72)

<a id="rule-f02807722f883"></a> `sm120_gemm_f4_f4_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L72)

<a id="rule-9bd4847e7d7c7"></a> `sm120_gemm_f4_f6_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L72)

<a id="rule-33ba193dd3dd8"></a> `sm120_gemm_f4_f6_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L123)

<a id="rule-aa4952ca12b2b"></a> `sm120_gemm_f4_f6_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L72)

<a id="rule-928e915e22be4"></a> `sm120_gemm_f4_f6_f16_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L123)

<a id="rule-85e664c8fffba"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L74)

<a id="rule-34d0cdf52d959"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L127)

<a id="rule-1b7f4d3e3c7d3"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L74)

<a id="rule-c2950cea8a12d"></a> `sm120_gemm_f4_f6_f16_tensor_op_narrow_output`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L127)

<a id="rule-2414d49c303c1"></a> `sm120_gemm_f4_f6_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L72)

<a id="rule-049fd60a2f649"></a> `sm120_gemm_f4_f6_f32_tensor_op`。B 以元素计的对齐数等于 8 除以 `ElementB` 的逻辑位宽，即该路径按 8 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L123)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
