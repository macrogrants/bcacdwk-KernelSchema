# SM90 · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f9c23fd1b4c7b"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L65)

<a id="rule-cf0ca0e7a8855"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L127)

<a id="rule-6688186b0d1b5"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L190)

<a id="rule-59d1816f8491c"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L253)

<a id="rule-b4b2ac6eaa0c4"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L65)

<a id="rule-07a55ee3314cc"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L127)

<a id="rule-db5692434652c"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L190)

<a id="rule-34c3be0df14e2"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L253)

<a id="rule-68d52c813a4e9"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L65)

<a id="rule-d18190e8df2f0"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L127)

<a id="rule-0dbb61c8625ba"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L190)

<a id="rule-32b104ef3302b"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L65)

<a id="rule-607c687234e7f"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L127)

<a id="rule-49a18cc5ae146"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L190)

<a id="rule-4f1412665d0aa"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L65)

<a id="rule-4c6005b75e013"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L127)

<a id="rule-a4e9519e8e3b8"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L65)

<a id="rule-e0e6aeaa2b7a3"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L127)

<a id="rule-40c28b493300b"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L65)

<a id="rule-720c2a652f1a8"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L127)

<a id="rule-8f9cf66e46dad"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L65)

<a id="rule-d7e29536acfe1"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L127)

<a id="rule-288017dfa55a5"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L70)

<a id="rule-f445aa04c97e1"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L132)

<a id="rule-fb121a9631e25"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L195)

<a id="rule-b1073d37050b3"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L258)

<a id="rule-4245b85ef3222"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L70)

<a id="rule-88ecb4931e16e"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L132)

<a id="rule-f1a45015b4499"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L195)

<a id="rule-c48782ef3152b"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L258)

<a id="rule-b4f01bd799d9d"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L70)

<a id="rule-7918af8d5ca76"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L132)

<a id="rule-34e71f280d2b6"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L195)

<a id="rule-4032392247364"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L70)

<a id="rule-9f255a99b9ef6"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L132)

<a id="rule-5815801cd8cb0"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L195)

<a id="rule-11ecbb01bbcc1"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L70)

<a id="rule-5d8b485cc1073"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L132)

<a id="rule-409ec42fe5be8"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L70)

<a id="rule-6aee9288c8858"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L132)

<a id="rule-4f320ae897650"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L70)

<a id="rule-e9ba60f989e11"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L132)

<a id="rule-e8d730878371b"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L70)

<a id="rule-0b4c03c9debbb"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L132)

<a id="rule-0323c82f3a226"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L75)

<a id="rule-1a7c0c2f4c373"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L137)

<a id="rule-29a152b8364a5"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L200)

<a id="rule-fbb34cdd1e0a4"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L263)

<a id="rule-6ef622f75c58c"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L75)

<a id="rule-45c41986641d0"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L137)

<a id="rule-5e320c1a3a1a8"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L200)

<a id="rule-72ae54ae2910a"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L263)

<a id="rule-f5efbeb8731d9"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L75)

<a id="rule-f4d881cd18a62"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L137)

<a id="rule-71f73fe6f97f6"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L200)

<a id="rule-892791c4cadd3"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L75)

<a id="rule-7732a97482cc1"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L137)

<a id="rule-e895d83ba76d9"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L200)

<a id="rule-2263a1fa1f180"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L75)

<a id="rule-627825ae826c9"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L137)

<a id="rule-b6b6916e1942c"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L75)

<a id="rule-801a618cb9fef"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L137)

<a id="rule-f3d431a1b6cc9"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L75)

<a id="rule-4354213d2062f"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L137)

<a id="rule-b2a7857f2fb87"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L75)

<a id="rule-77fb9dafe5138"></a> `sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L137)

<a id="rule-1554a2e14a5ae"></a> `mha_sm90`。MMA 组织 `gemm0NbGmmaGrps` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L68)

<a id="rule-e3f339ff8ae43"></a> `mha_sm90`。MMA 组织 `gemm1NbGmmaGrps` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L95)

<a id="rule-20a8fc19aca51"></a> `mha_sm90`。tile 配置 `beamSearchGemm0CtaTileNbTokens` 取 `exactDiv(gemm0CtaTileNbTokens, beamWidth)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L133)

<a id="rule-de6d604f23cb8"></a> `mha_sm90`。tile 配置 `gemm0CtaTileNbTokens` 取 `gemm0WarpGrpTileNbTokens * gemm0NbGmmaGrps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L94)

<a id="rule-e34ebb084b729"></a> `mha_sm90`。tile 配置 `gemm1CtaTileNbTokens` 取 `gemm0CtaTileNbTokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L98)

<a id="rule-678b942fca48e"></a> `mha_sm90`。warp 数 `gemm0NbWarps` 取 `gmmaWarpsPerGrp * gemm0NbGmmaGrps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L70)

<a id="rule-b95010153a375"></a> `mha_sm90`。warp 数 `gemm1NbWarps` 取 `gmmaWarpsPerGrp * gemm1NbGmmaGrps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L97)

<a id="rule-1a50375ce8ef2"></a> `mha_sm90`。warp 数 `gmmaWarpsPerGrp` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L66)

<a id="rule-04a07b5e19d1a"></a> `mha_sm90`。warp 数 `nbIOWarps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L100)

<a id="rule-015165c247fd6"></a> `mha_sm90`。warp 数 `nbWarps` 取 `gemm0NbWarps + gemm1NbWarps + nbIOWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L104)

<a id="rule-5888a77fe1df7"></a> `mha_sm90`。warp 配置 `gemm0WarpGrpTileNbTokens` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L93)

<a id="rule-fd032655d209f"></a> `mha_sm90`。warp 配置 `gmmaWarpGrpSize` 取 `warp_size * gmmaWarpsPerGrp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L67)

<a id="rule-03388d1ab7070"></a> `mha_sm90`。块配置 `multiBlockMinNbTilesPerCta` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L102)

<a id="rule-5db9d5503c1e1"></a> `mha_sm90`。块配置 `multiBlockMinNbTiles` 取 `multiBlockMinNbTilesPerCta * 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L103)

<a id="rule-768eea532c36c"></a> `::BatchPrefillWithRaggedKVCacheDispatched`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_PREFILL_SM90_CUH_`。尺寸 `CTA_TILE_SIZE` 取 `getCTATileSize<HEAD_DIM_QK, HEAD_DIM_VO, CAUSAL>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/prefill_sm90.cuh#L556)

<a id="rule-b4cacf15b90de"></a> `::CutlassSegmentGEMMSM90Run`。分支 `编译分支 FLASHINFER_GEMM_GROUP_GEMM_SM90_CUH_，条件分支 (std::is_same_v<WEIGHT_LAYOUT, cutlass::layout::RowMajor> && sizeof(DTypeIn) == 1)，前项的 else 分支`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L77)

<a id="rule-5cdb7b6dd83e9"></a> `::CutlassSegmentGEMMSM90Run`。分支 `编译分支 FLASHINFER_GEMM_GROUP_GEMM_SM90_CUH_，条件分支 (std::is_same_v<WEIGHT_LAYOUT, cutlass::layout::RowMajor> && sizeof(DTypeIn) == 1)，前项的 else 分支`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L80)

<a id="rule-ca764e4cce833"></a> `::CutlassSegmentGEMMSM90Run`。分支 `编译分支 FLASHINFER_GEMM_GROUP_GEMM_SM90_CUH_，条件分支 (std::is_same_v<WEIGHT_LAYOUT, cutlass::layout::RowMajor> && sizeof(DTypeIn) == 1)，前项的 else 分支`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L83)

<a id="rule-2dc440bfe8c59"></a> `::FP8PrefillWithKVCacheKernel`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_`。线程数 `NUM_COPY_THREADS` 取 `Ktraits::NUM_PRODUCER_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L59)

<a id="rule-6fbd9e803a926"></a> `::FP8PrefillWithKVCacheKernel`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_PREFILL_SM90_CUH_`。线程数 `NUM_MMA_THREADS` 取 `Ktraits::NUM_MMA_THREADS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/prefill_sm90.cuh#L56)

<a id="rule-1fd0d1bfca7e8"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == GMMA::LayoutType::INTERLEAVE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L242)

<a id="rule-6eb89b7315215"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)`。步幅 `expected_stride_10` 取 `W`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L245)

<a id="rule-d8d4f06a95b5c"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L241)

<a id="rule-6be9113f6a229"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L249)

<a id="rule-a6f7f48ea0ac1"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L244)

<a id="rule-bd66171f4f50c"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)`。步幅 `stride_11` 取 `stride<1,1>(canonical_layout)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L250)

<a id="rule-6794696b0da54"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)`。步幅 `expected_stride_00` 取 `W`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L277)

<a id="rule-10e1b3a689cb7"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)`。步幅 `expected_stride_10` 取 `(LAYOUT_TYPE == GMMA::LayoutType::INTERLEAVE) ? stride<1,0>(canonical_layout) : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L280)

<a id="rule-d04dbe4aec381"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)`。步幅 `stride_00` 取 `stride<0,0>(canonical_layout)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L276)

<a id="rule-ebbe3aa8967cf"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)`。步幅 `stride_01` 取 `stride<0,1>(canonical_layout)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L284)

<a id="rule-68ac2d2a8d6ed"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)`。步幅 `stride_10` 取 `stride<1,0>(canonical_layout)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L279)

<a id="rule-bc3fc6e54fa68"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == LayoutType::INTERLEAVE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L248)

<a id="rule-f0ab5d64ba955"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == LayoutType::INTERLEAVE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L248)

<a id="rule-e7722a9d1c8e0"></a> `::GmmaDescriptor make_gmma_desc`。分支 `条件分支 (MajorMode == Major::MN)`。步幅 `expected_stride_00` 取 `LAYOUT_TYPE == LayoutType::INTERLEAVE ? stride<0,0>(canonical_layout) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L249)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
