# SM72 · 输入与测试条件

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ff49292d2ba39"></a> `SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L84)

<a id="rule-2c0adc96e2806"></a> `SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L115)

<a id="rule-6c72a1e61569d"></a> `SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L149)

<a id="rule-740a805f58f4a"></a> `SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L84)

<a id="rule-4684dcb11e1b5"></a> `SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L115)

<a id="rule-fe151a81384a9"></a> `SM75_Device_Gemm_s8t_s8n_s32n_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_wmma_tensor_op_s32_sm72.cu#L149)

<a id="rule-e74c10dab7827"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L84)

<a id="rule-a91678b183d0d"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L116)

<a id="rule-a34658be9e654"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L150)

<a id="rule-7f16ce457d7fc"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L184)

<a id="rule-c672214f98466"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L84)

<a id="rule-31c95c1c3ec0b"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L116)

<a id="rule-eb607c92b6ffb"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L150)

<a id="rule-7dbb330a09e68"></a> `SM75_Device_Gemm_s8t_s8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_wmma_tensor_op_s32_sm72.cu#L184)

<a id="rule-3eff6f3c443a2"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L82)

<a id="rule-48dff5d9bf55c"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L111)

<a id="rule-c29fb8be3417a"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L143)

<a id="rule-b85713d8e891b"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L175)

<a id="rule-764d41a66757a"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L82)

<a id="rule-303e1d61d3d14"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L111)

<a id="rule-bb2789a27e765"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L143)

<a id="rule-79917bc7fded8"></a> `SM75_Device_Gemm_s8t_s8n_s8n_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8n_wmma_tensor_op_s32_sm72.cu#L175)

<a id="rule-363cfa0e0aafe"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L82)

<a id="rule-48e3cebbc11a4"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L112)

<a id="rule-a62e1ccf2a992"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L144)

<a id="rule-c231de34cd88d"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L176)

<a id="rule-ddf7dbdc2a8ea"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L82)

<a id="rule-527e2b564cd25"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L112)

<a id="rule-e9800693010af"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L144)

<a id="rule-9cde84571e6c3"></a> `SM75_Device_Gemm_s8t_s8n_s8t_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s8t_wmma_tensor_op_s32_sm72.cu#L176)

<a id="rule-b321b7d805ddb"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L84)

<a id="rule-594b4e22c713f"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L115)

<a id="rule-9e5af6ce8e7a6"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L149)

<a id="rule-18124f57b8490"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L183)

<a id="rule-2889f8b1bd39d"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L84)

<a id="rule-ecd29dfb64c5b"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L115)

<a id="rule-794346fef6a71"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L149)

<a id="rule-31a50f6bfed99"></a> `SM75_Device_Gemm_u8t_u8n_s32t_wmma_tensor_op_s32 / 64x128x64_32x64x64_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_u8t_u8n_s32t_wmma_tensor_op_s32_sm72.cu#L183)

[返回SM72 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-98e409998)
