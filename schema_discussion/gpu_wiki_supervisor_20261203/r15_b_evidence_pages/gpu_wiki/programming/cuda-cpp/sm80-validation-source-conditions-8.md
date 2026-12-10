# SM80 · 输入与测试条件（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-39020c80aaede"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L285)

<a id="rule-cc2312ba97412"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L303)

<a id="rule-06fa4558919fe"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L321)

<a id="rule-7355031eba778"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L339)

<a id="rule-3beed40d53ee7"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 16x64x64_16x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L83)

<a id="rule-7c019d7b52327"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 16x128x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L114)

<a id="rule-58a9547cc8360"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 16x256x64_16x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L145)

<a id="rule-668e8db43afbb"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x16x64_16x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L176)

<a id="rule-266c60a269124"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x16x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L207)

<a id="rule-93ad527b46220"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x16x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L238)

<a id="rule-141f18ff112a6"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x32x32_16x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L269)

<a id="rule-a9cb26f0f6517"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L300)

<a id="rule-3df618382e43b"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_16x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L331)

<a id="rule-43b12a0eb1d5a"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L362)

<a id="rule-a2276b62c51eb"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L393)

<a id="rule-9e504c032cb2d"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x256x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L424)

<a id="rule-ee284edc8982e"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L455)

<a id="rule-d64ccc8ace752"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_64x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L486)

<a id="rule-033ffca6139af"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L517)

<a id="rule-eda38a937eefd"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L548)

<a id="rule-d40a6b3db0e5d"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L579)

<a id="rule-26e5945ce0647"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x32x64_16x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L610)

<a id="rule-492439e012ef8"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L641)

<a id="rule-b9a88cfe503a3"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x64_16x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L672)

<a id="rule-8f7e21c3731f8"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L703)

<a id="rule-41657846723d1"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L734)

<a id="rule-0fd582d76aa01"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x256x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L765)

<a id="rule-b2d0a291ee25c"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L796)

<a id="rule-1f7ba42e38a5d"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L827)

<a id="rule-aa2357fccda50"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L858)

<a id="rule-1aa87cbd310ee"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L889)

<a id="rule-e132255bcba05"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x32x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L920)

<a id="rule-304fd8cb3a3ca"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 16x64x64_16x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L83)

<a id="rule-f96c9ea55a7da"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 16x128x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L114)

<a id="rule-ce3eada29cfc1"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 16x256x64_16x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L145)

<a id="rule-03da6473ca170"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x16x64_16x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L176)

<a id="rule-b0e364bef923b"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x16x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L207)

<a id="rule-e9d54766318c8"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x16x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L238)

<a id="rule-e00626e2b1142"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x32x32_16x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L269)

<a id="rule-2e21305472b91"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L300)

<a id="rule-1dbe5e5920aeb"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_16x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L331)

<a id="rule-07d5cbb6b0bd0"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L362)

<a id="rule-e4b4d0a7e223f"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L393)

<a id="rule-54a072b6da0b2"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x256x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L424)

<a id="rule-b945dd0c1d43d"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L455)

<a id="rule-0e5d31424c3de"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_64x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L486)

<a id="rule-4c558dee21c18"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L517)

<a id="rule-5aecfb2d082e3"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L548)

<a id="rule-495d463989737"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L579)

<a id="rule-78a46b4410baa"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x32x64_16x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L610)

<a id="rule-2ecd836e94e60"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L641)

<a id="rule-ac9b08eee2002"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x64_16x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L672)

<a id="rule-0c0cbfa6b3c8a"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L703)

<a id="rule-0b8657cd373dc"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L734)

<a id="rule-2272be3697f59"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x256x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L765)

<a id="rule-12e000daf45bb"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L796)

<a id="rule-e5b4d49afeacf"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L827)

<a id="rule-db128e253a7e9"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L858)

<a id="rule-94cbcdf62eff5"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L889)

<a id="rule-6af70b439630f"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x32x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm80.cu#L920)

<a id="rule-16940d622c2df"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L68)

<a id="rule-eb4b4793e58cd"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L86)

<a id="rule-f03f51ef4bed2"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L104)

<a id="rule-ba09e5a01f1b7"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L122)

<a id="rule-d3568ebca472e"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L140)

<a id="rule-76751bb1aaf18"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L158)

<a id="rule-a64b15c79a04d"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-1230407382b3d"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L194)

<a id="rule-79f07dd125e01"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L212)

<a id="rule-e56d26f0714c8"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L230)

<a id="rule-7a0ac92e6da2c"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L248)

<a id="rule-5c13c4e1c2863"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L266)

<a id="rule-06076a0c3259e"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L284)

<a id="rule-aac12a64643b1"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L302)

<a id="rule-4d6d1dfbaf5f4"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L320)

<a id="rule-777cde2f08b11"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L338)

<a id="rule-7e9c8d269bef8"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L68)

<a id="rule-3544977445e54"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L86)

<a id="rule-64854a7c18677"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L104)

<a id="rule-91635f87787d2"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L122)

<a id="rule-51f0533fb8ba3"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L140)

<a id="rule-7f037066e0be3"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L158)

<a id="rule-a8318fc45554e"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L176)

<a id="rule-a962445109b2e"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L194)

<a id="rule-f57272cfe6d23"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L212)

<a id="rule-99d471332eeac"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L230)

<a id="rule-467d33c997bff"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L248)

<a id="rule-968dafa1e077a"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L266)

<a id="rule-2a0e76abd9aa3"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L284)

<a id="rule-bbfaca84678dc"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L302)

<a id="rule-eb58d45e1da43"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L320)

<a id="rule-455f8b4d91680"></a> `SM80_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm80.cu#L338)

<a id="rule-eb9088e617b2b"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L68)

<a id="rule-2be57157c86c3"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L86)

<a id="rule-2013322796368"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L104)

<a id="rule-d157ab450d9fc"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L122)

<a id="rule-1e2d0f8515781"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L140)

<a id="rule-8bd0bfb63e363"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L158)

<a id="rule-9789dccd92f50"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L176)

<a id="rule-3dab7bde8bf52"></a> `SM80_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm80.cu#L194)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
