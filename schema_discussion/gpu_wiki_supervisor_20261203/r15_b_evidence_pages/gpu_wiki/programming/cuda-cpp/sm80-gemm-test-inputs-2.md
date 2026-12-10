# SM80 gemm · 测试定义要求哪些输入（2）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-6bd4b6fe5e389"></a> **`SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64_gaussian, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L57)

<a id="case-2d4682c5896b9"></a> **`SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64_gaussian, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L57)

<a id="case-61a9e43eeee75"></a> **`SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `int8_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-8cb3b2c8dea37"></a> **`SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `int8_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-e19be949e2aa7"></a> **`SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `int8_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-519be6d647472"></a> **`SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `int8_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-cfe39af5adf9d"></a> **`SM80_Device_GemmUniversal_f16t_s8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `int8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-c768931030188"></a> **`SM80_Device_GemmUniversal_f16t_s8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `int8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-f0cbb7cd852a5"></a> **`SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `uint8_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-540766246b4f0"></a> **`SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `uint8_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-90687a53abed6"></a> **`SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `uint8_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-f198772d78550"></a> **`SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `uint8_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-9c9eb3eb8c142"></a> **`SM80_Device_GemmUniversal_f16t_u8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `uint8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-2cf3e3c73f0d0"></a> **`SM80_Device_GemmUniversal_f16t_u8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `half_t`；B 元素 `uint8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-00ff1abe29856"></a> **`SM80_Device_GemmUniversal_s4t_s8n_s32t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int4b_t`；B 元素 `int8_t`；输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s4t_s8n_s32t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-fb37940ba3fcc"></a> **`SM80_Device_GemmUniversal_s4t_s8n_s32t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int4b_t`；B 元素 `int8_t`；输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s4t_s8n_s32t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-845960d60e00f"></a> **`SM80_Device_GemmUniversal_s4t_s8n_s8t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int4b_t`；B 元素 `int8_t`；输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s4t_s8n_s8t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-b89bcd6adc0b6"></a> **`SM80_Device_GemmUniversal_s4t_s8n_s8t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int4b_t`；B 元素 `int8_t`；输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s4t_s8n_s8t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-bcf352dfee4d5"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L93)

<a id="case-227bde03bc8a2"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L93)

<a id="case-6f5dd316b3ebe"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L57)

<a id="case-a407e3183344c"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L57)

<a id="case-ee0708fc88e11"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x16x32_64x16x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L310)

<a id="case-9014208153291"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x16x32_64x16x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L310)

<a id="case-487d8c500cb3a"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x16x64_64x16x64`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L346)

<a id="case-9bb91420951c4"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x16x64_64x16x64`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L346)

<a id="case-f2f69b5fe8699"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x32x32_64x32x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L274)

<a id="case-90efc055c42c4"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x32x32_64x32x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L274)

<a id="case-a3fce02a15f4b"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L201)

<a id="case-5505440e276c5"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L201)

<a id="case-6ba142201e7eb"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x64x32_64x64x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L237)

<a id="case-3ce931fe6c2ba"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x64x32_64x64x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L237)

<a id="case-67deb8268aae6"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L129)

<a id="case-95376cf5d328b"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L129)

<a id="case-99e165bad19df"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 64x64x32_32x32x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L165)

<a id="case-38e3db9beb492"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32, 64x64x32_32x32x32`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L165)

<a id="case-efeeb618dabfb"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-7e35df4956669"></a> **`SM80_Device_GemmUniversal_s8t_bf16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `bfloat16_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-1ea7a43e6b61c"></a> **`SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-5140dba992cf3"></a> **`SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-5e88e6a8ccdfe"></a> **`SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-e1d9a09eba8b8"></a> **`SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-501a16e7b7bbd"></a> **`SM80_Device_GemmUniversal_s8t_f16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `half_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-5c828ef2dd6eb"></a> **`SM80_Device_GemmUniversal_s8t_f16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `half_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-6868d120cf6ee"></a> **`SM80_Device_GemmUniversal_s8t_s4n_s32t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `int4b_t`；输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_s4n_s32t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-78a5e3507ead5"></a> **`SM80_Device_GemmUniversal_s8t_s4n_s32t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `int4b_t`；输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_s4n_s32t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-06d207e7a3499"></a> **`SM80_Device_GemmUniversal_s8t_s4n_s8t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `int4b_t`；输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_s4n_s8t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-42af516ea655b"></a> **`SM80_Device_GemmUniversal_s8t_s4n_s8t_mixed_input_tensor_op_s32, 128x128x64_64x64x64`**。A 元素 `int8_t`；B 元素 `int4b_t`；输出元素 `int8_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_s4n_s8t_mixed_input_tensor_op_s32_sm80.cu#L57)

<a id="case-8205a7b647667"></a> **`SM80_Device_GemmUniversal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-5ada6e366e3eb"></a> **`SM80_Device_GemmUniversal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `bfloat16_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-9c579eed8d25d"></a> **`SM80_Device_GemmUniversal_u8t_bf16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `bfloat16_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-aee52db876790"></a> **`SM80_Device_GemmUniversal_u8t_bf16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `bfloat16_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-273a2f8da09f0"></a> **`SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-288c7e0554a80"></a> **`SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f16, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L59)

<a id="case-6b4ad7f9b245e"></a> **`SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-253e9dd21bd7c"></a> **`SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-09209dc50e9f8"></a> **`SM80_Device_GemmUniversal_u8t_f16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `half_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-878bea379243a"></a> **`SM80_Device_GemmUniversal_u8t_f16n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `uint8_t`；B 元素 `half_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-e4fc10624d183"></a> **`SM80_Device_GemmWithBroadcast_f16t_f16n_f16t_tensor_op_f16, 128x128_32x3_64x64x32_16x8x16`**。A 元素 `half_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；目标架构 SM80；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×8×16。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L244)

<a id="case-59182ba0317b2"></a> **`SM80_Device_GemmWithBroadcast_f16t_f16n_f16t_tensor_op_f16, 128x128_32x3_64x64x32_16x8x16`**。A 元素 `half_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `half_t`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；目标架构 SM80；CTA tile 128×128×32；warp tile 64×64×32；单条指令形状 16×8×16。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_broadcast_sm80.cu#L244)

<a id="case-2d419a8897e81"></a> **`SM80_Device_GemmWithReduction_dReLU_bGrad_f16t_f16n_f16n_tensor_op_f32, 128x128x32_64x64x32`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16t_f16n_f16n_tensorop_f32_sm80.cu#L75)

<a id="case-1ed4c9be877b0"></a> **`SM80_Device_GemmWithReduction_dReLU_bGrad_f16t_f16n_f16n_tensor_op_f32, 128x128x32_64x64x32`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16t_f16n_f16n_tensorop_f32_sm80.cu#L75)

<a id="case-ab5f249bd1402"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x128x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L421)

<a id="case-327483e70f372"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x128x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L421)

<a id="case-9e3a9f3b8da7a"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L582)

<a id="case-c85e81124bcc9"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L582)

<a id="case-8e9a589336b2c"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x256x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L380)

<a id="case-c654dd43293a4"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x256x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L380)

<a id="case-21092c5cdc4bf"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L542)

<a id="case-2140136d6a73b"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L542)

<a id="case-9076a92872969"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x64x1024_64x32x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L502)

<a id="case-7a86dea6bec8f"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x64x1024_64x32x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L502)

<a id="case-4dcdbc3a8d81a"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x64x512_64x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L662)

<a id="case-f27103aed2080"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 128x64x512_64x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L662)

<a id="case-9ceb1bcdc9aab"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x128x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L401)

<a id="case-ba5ae4d143e49"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x128x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L401)

<a id="case-7ca1a86e7acd1"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L562)

<a id="case-2b5ba71329561"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L562)

<a id="case-6d60f33973778"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x64x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L442)

<a id="case-d7ba39100af3e"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x64x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L442)

<a id="case-b6a75cbc9afee"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x64x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L602)

<a id="case-4480b788a8a59"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 256x64x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L602)

<a id="case-aa3c2c40b1edf"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x128x1024_32x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L482)

<a id="case-bde3f7ba5603b"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x128x1024_32x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L482)

<a id="case-7b4f732e2800f"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x128x512_32x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L642)

<a id="case-b0d99e76cf8b6"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x128x512_32x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L642)

<a id="case-2d741c5079999"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x256x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L462)

<a id="case-1f8fa5676043b"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x256x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L462)

<a id="case-8f67183a41b72"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L622)

<a id="case-3f844d60eb350"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L622)

<a id="case-d32f148f9d720"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x64x1024_32x32x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L522)

<a id="case-606a3733124cb"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x64x1024_32x32x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L522)

<a id="case-2c99ddf891844"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x64x512_32x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L682)

<a id="case-3a6aece4b09b4"></a> **`SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32, 64x64x512_32x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L682)

<a id="case-e5392a9aad77b"></a> **`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x128x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L93)

<a id="case-471729b40c500"></a> **`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x128x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L93)

<a id="case-2ad6928e01b5d"></a> **`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L254)

<a id="case-d21604dae25e5"></a> **`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L254)

<a id="case-e24a9ccd67633"></a> **`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x256x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L53)

<a id="case-460d778a8e4c0"></a> **`SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x256x1024_64x64x1024`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L53)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
