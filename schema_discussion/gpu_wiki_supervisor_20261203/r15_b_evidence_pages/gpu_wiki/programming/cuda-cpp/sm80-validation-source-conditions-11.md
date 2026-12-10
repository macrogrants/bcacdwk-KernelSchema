# SM80 · 输入与测试条件（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1d97578a5e2fb"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L222)

<a id="rule-a4697159bca37"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L241)

<a id="rule-a46fcaac02a36"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L260)

<a id="rule-8489a69245b95"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L279)

<a id="rule-e4c9fe294fe3c"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L298)

<a id="rule-956883eb3ee43"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L317)

<a id="rule-2647b89c6acf9"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L336)

<a id="rule-bef47752a054d"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L355)

<a id="rule-38a24041841d7"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L83)

<a id="rule-5e73186db8315"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L114)

<a id="rule-a7971b8d2e7db"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-b44177ef5fcc8"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-da0f706631512"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L207)

<a id="rule-04d4bb1a9d813"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L238)

<a id="rule-f698a25c73abd"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L269)

<a id="rule-e7bd4908071d7"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L300)

<a id="rule-d39e70d30585f"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L333)

<a id="rule-4cec4ac0ec50a"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L364)

<a id="rule-7464eec9d7e7d"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L395)

<a id="rule-de54322e01973"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L426)

<a id="rule-76734f67eb486"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L457)

<a id="rule-abef56a9028f6"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L488)

<a id="rule-99ace6a71de85"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L519)

<a id="rule-18792456d2409"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L550)

<a id="rule-0956a9cf81392"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L83)

<a id="rule-c516b57494389"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L114)

<a id="rule-2479a444676cf"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-83a341e82c35e"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-74e005dbc8bd9"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L207)

<a id="rule-47622c4128028"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L238)

<a id="rule-ffe26d18e96d5"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L269)

<a id="rule-4325e75de208a"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L300)

<a id="rule-0c3f475e17a1e"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L333)

<a id="rule-2d5b2d958efa2"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L364)

<a id="rule-552a070f49c49"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L395)

<a id="rule-50485f7fb0a02"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L426)

<a id="rule-dc48d636a6bcb"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L457)

<a id="rule-6af1d9cffb654"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L488)

<a id="rule-66383054f8421"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L519)

<a id="rule-035bf8cb304b3"></a> `SM80_Device_Gemm_tf32n_tf32n_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32n_f32t_tensor_op_f32_sm80.cu#L550)

<a id="rule-039fee79aa2ed"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L83)

<a id="rule-dc28eadf846d3"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L114)

<a id="rule-41ef716851c54"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-9dc4d88601675"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-78ac19b7a2c7e"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L207)

<a id="rule-4c9c355a1c87e"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L238)

<a id="rule-8d577d8955ca6"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L269)

<a id="rule-db8c5b260955b"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L300)

<a id="rule-5b78026c8a0a3"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L333)

<a id="rule-d4243df3d262a"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L364)

<a id="rule-5a919b1ef3684"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L395)

<a id="rule-211e68457b709"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L426)

<a id="rule-816555116db1e"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L457)

<a id="rule-0c98f6637420c"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L488)

<a id="rule-a0d1b2bfa2eed"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L519)

<a id="rule-8b6517ea29616"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L550)

<a id="rule-545647c2364f9"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L83)

<a id="rule-db6de840b7893"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L114)

<a id="rule-bfa4bca05d25c"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-3cd7a557b5db1"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-9110a47f8735e"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L207)

<a id="rule-b1dc7a4c8b91a"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L238)

<a id="rule-16600ceb827ef"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L269)

<a id="rule-8a3e0719b3c3c"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L300)

<a id="rule-52ba94cda7347"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L333)

<a id="rule-9d7eae6d278e9"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L364)

<a id="rule-e10ecf5fca17e"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L395)

<a id="rule-314306749dcf9"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L426)

<a id="rule-2cfb1f164bca1"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L457)

<a id="rule-37468f60375c5"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L488)

<a id="rule-5ac66aeaa5bd5"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L519)

<a id="rule-01d40f6381c77"></a> `SM80_Device_Gemm_tf32n_tf32t_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32n_tf32t_f32t_tensor_op_f32_sm80.cu#L550)

<a id="rule-c582a8d362d23"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L83)

<a id="rule-cd9fff68f342e"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L114)

<a id="rule-7fd01dc72db55"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-dde21ec5560c5"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-0ce9c31b98a48"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L207)

<a id="rule-bbd96012402cb"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L238)

<a id="rule-c89c2b50796cf"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L269)

<a id="rule-a5836ac00c19b"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L302)

<a id="rule-8a9516589eb37"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L333)

<a id="rule-b055ad3299fa3"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L364)

<a id="rule-cbc52f7d4c83e"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L395)

<a id="rule-e120b8963df7a"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L426)

<a id="rule-c3abc16148d49"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L457)

<a id="rule-75b7cd8b774c4"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L488)

<a id="rule-f92a1c8b8056d"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L83)

<a id="rule-78573ce7fd279"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L114)

<a id="rule-503458f638935"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L145)

<a id="rule-7143947a7ae75"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-d5f5ee198356c"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L207)

<a id="rule-de71382398b6e"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L238)

<a id="rule-74b7a23788605"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L269)

<a id="rule-1d9d4b0731a24"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L302)

<a id="rule-862d501e858ac"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L333)

<a id="rule-d8d3100fba812"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L364)

<a id="rule-9d3474bea31f5"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L395)

<a id="rule-179b9fd5dd983"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L426)

<a id="rule-22382d16566f5"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L457)

<a id="rule-8c7f069c3eb3d"></a> `SM80_Device_Gemm_tf32t_tf32n_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32n_f32t_tensor_op_f32_sm80.cu#L488)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
