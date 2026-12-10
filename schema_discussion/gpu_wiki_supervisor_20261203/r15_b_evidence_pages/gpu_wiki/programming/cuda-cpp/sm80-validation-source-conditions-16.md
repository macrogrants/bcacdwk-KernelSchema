# SM80 · 输入与测试条件（16）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fb9107ba2cf06"></a> `SM80_Device_Syr2k_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L97)

<a id="rule-f6e77ea6114df"></a> `SM80_Device_Syr2k_cf64n_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L145)

<a id="rule-3dd6a92e56c2e"></a> `SM80_Device_Syr2k_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L97)

<a id="rule-f947dab582c1d"></a> `SM80_Device_Syr2k_cf64n_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L145)

<a id="rule-a1b75529a5d8a"></a> `SM80_Device_Syr2k_f32n_f32n_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f32n_f32n_tensor_op_fast_f32_sm80.cu#L88)

<a id="rule-de40885144e47"></a> `SM80_Device_Syr2k_f32n_f32n_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f32n_f32n_tensor_op_fast_f32_sm80.cu#L128)

<a id="rule-f0a1b4af799fa"></a> `SM80_Device_Syr2k_f32n_f32n_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f32n_f32n_tensor_op_fast_f32_sm80.cu#L88)

<a id="rule-1544b27a97229"></a> `SM80_Device_Syr2k_f32n_f32n_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f32n_f32n_tensor_op_fast_f32_sm80.cu#L128)

<a id="rule-e9b254b139065"></a> `SM80_Device_Syr2k_f32t_f32n_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f32t_f32n_tensor_op_fast_f32_sm80.cu#L88)

<a id="rule-dc67e3d01df91"></a> `SM80_Device_Syr2k_f32t_f32n_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f32t_f32n_tensor_op_fast_f32_sm80.cu#L128)

<a id="rule-328f66da46bb3"></a> `SM80_Device_Syr2k_f32t_f32n_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f32t_f32n_tensor_op_fast_f32_sm80.cu#L88)

<a id="rule-243caba0fe936"></a> `SM80_Device_Syr2k_f32t_f32n_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f32t_f32n_tensor_op_fast_f32_sm80.cu#L128)

<a id="rule-28afccf955630"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L88)

<a id="rule-bc4e559845d0e"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L128)

<a id="rule-793d3b2de17a6"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L168)

<a id="rule-b5bf2300e38e3"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L208)

<a id="rule-5a669a3744d37"></a> `SM80_Device_Syr2k_f64n_f64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L248)

<a id="rule-9e95d029b157a"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L88)

<a id="rule-6b133a6eff3c0"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L128)

<a id="rule-c613dbf4d5781"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L168)

<a id="rule-ef2d876af697b"></a> `SM80_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L208)

<a id="rule-dfc0639802efa"></a> `SM80_Device_Syr2k_f64n_f64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64n_tensor_op_f64_sm80.cu#L248)

<a id="rule-c7c86c80ca3b1"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L88)

<a id="rule-586d93b685fbd"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L128)

<a id="rule-2821572f3b167"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L168)

<a id="rule-c49966640f7d2"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L208)

<a id="rule-5278ffe8616c2"></a> `SM80_Device_Syr2k_f64n_f64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L248)

<a id="rule-8bb4601f9b854"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L88)

<a id="rule-22daf3c1eadf1"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L128)

<a id="rule-8e5aa46811c73"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L168)

<a id="rule-038aa29e20ec3"></a> `SM80_Device_Syr2k_f64n_f64t_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L208)

<a id="rule-d2ff5994ff553"></a> `SM80_Device_Syr2k_f64n_f64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64n_f64t_tensor_op_f64_sm80.cu#L248)

<a id="rule-69feeb9ff8df3"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L88)

<a id="rule-25f40ac0ad979"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L128)

<a id="rule-4b9abc0304070"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L168)

<a id="rule-2286586128766"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L208)

<a id="rule-834e58f05623f"></a> `SM80_Device_Syr2k_f64t_f64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L248)

<a id="rule-de9027dff9df9"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L88)

<a id="rule-0a75f5d3aabdb"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L128)

<a id="rule-0ece4efa9b46e"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L168)

<a id="rule-2282d9a475a78"></a> `SM80_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L208)

<a id="rule-8f13c5d1662c3"></a> `SM80_Device_Syr2k_f64t_f64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64t_f64n_tensor_op_f64_sm80.cu#L248)

<a id="rule-8808ccde3bd20"></a> `SM80_Device_Syr2k_tf32n_f32n_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L88)

<a id="rule-10612faf76199"></a> `SM80_Device_Syr2k_tf32n_f32n_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L128)

<a id="rule-ec995aa15e742"></a> `SM80_Device_Syr2k_tf32n_f32n_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L88)

<a id="rule-20af768f3245f"></a> `SM80_Device_Syr2k_tf32n_f32n_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L128)

<a id="rule-633f388e3ea6f"></a> `SM80_Device_Syr2k_tf32t_f32n_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L88)

<a id="rule-57162862ba734"></a> `SM80_Device_Syr2k_tf32t_f32n_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L128)

<a id="rule-99c9864215a24"></a> `SM80_Device_Syr2k_tf32t_f32n_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L88)

<a id="rule-717abf7eed4dc"></a> `SM80_Device_Syr2k_tf32t_f32n_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L128)

<a id="rule-20f3ea23e3d2f"></a> `SM80_Device_Herk_cf32n_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L91)

<a id="rule-2bb8811cb9596"></a> `SM80_Device_Herk_cf32n_cf32n_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L133)

<a id="rule-0cefa0d287f93"></a> `SM80_Device_Herk_cf32h_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L174)

<a id="rule-fc9d04da03018"></a> `SM80_Device_Herk_cf32h_cf32n_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L215)

<a id="rule-0678de3e0bcc6"></a> `SM80_Device_Herk_cf32n_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L91)

<a id="rule-fb9edd5074e12"></a> `SM80_Device_Herk_cf32n_cf32n_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L133)

<a id="rule-d567ab392837e"></a> `SM80_Device_Herk_cf32h_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L174)

<a id="rule-1731320d84cbb"></a> `SM80_Device_Herk_cf32h_cf32n_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_f32_sm80.cu#L215)

<a id="rule-7cd997868c823"></a> `SM80_Device_Herk_cf32n_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-0ffd3dbe2ab88"></a> `SM80_Device_Herk_cf32n_cf32n_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L133)

<a id="rule-23ef6e50b69a5"></a> `SM80_Device_Herk_cf32h_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L174)

<a id="rule-19dc8b917a3a1"></a> `SM80_Device_Herk_cf32h_cf32n_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L215)

<a id="rule-1e54aea8e7bb0"></a> `SM80_Device_Herk_cf32n_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-2291011eac277"></a> `SM80_Device_Herk_cf32n_cf32n_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L133)

<a id="rule-f8c7240af6dfc"></a> `SM80_Device_Herk_cf32h_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L174)

<a id="rule-97106811497e4"></a> `SM80_Device_Herk_cf32h_cf32n_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L215)

<a id="rule-c890ea48ba2e7"></a> `SM80_Device_Herk_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L89)

<a id="rule-14db1bb4e4b55"></a> `SM80_Device_Herk_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L130)

<a id="rule-0b2101074de0c"></a> `SM80_Device_Herk_cf64h_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L171)

<a id="rule-1096099ba08d5"></a> `SM80_Device_Herk_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L89)

<a id="rule-4c5f8c7396e91"></a> `SM80_Device_Herk_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L130)

<a id="rule-85f6798c51d4f"></a> `SM80_Device_Herk_cf64h_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L171)

<a id="rule-0f859730ee19f"></a> `SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L91)

<a id="rule-655dbb4ce66df"></a> `SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L132)

<a id="rule-5dd19ff73be0e"></a> `SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L91)

<a id="rule-d52a132ac2161"></a> `SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L132)

<a id="rule-d9dc36dca06b2"></a> `SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-b7195c4b484d1"></a> `SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L132)

<a id="rule-f4f17a482f83a"></a> `SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-32cd49aaff5ba"></a> `SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L132)

<a id="rule-a0270fd949a32"></a> `SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L91)

<a id="rule-7a3a3c64d54c8"></a> `SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L132)

<a id="rule-4076b192da5cd"></a> `SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L91)

<a id="rule-d2302b0687b7f"></a> `SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L132)

<a id="rule-1d11c04e809b5"></a> `SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-1b2f35229d37d"></a> `SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L132)

<a id="rule-51444b386ae2b"></a> `SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-dc856e582070d"></a> `SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L132)

<a id="rule-6192c1e21f519"></a> `SM80_Device_Syrk_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L90)

<a id="rule-c47bb56a88965"></a> `SM80_Device_Syrk_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L131)

<a id="rule-6d19efb0b58e8"></a> `SM80_Device_Syrk_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L90)

<a id="rule-c341ebc1fd6e4"></a> `SM80_Device_Syrk_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L131)

<a id="rule-be9f1ab3f280f"></a> `SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L90)

<a id="rule-d61ad770a7982"></a> `SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L90)

<a id="rule-00d9ed7c3c96d"></a> `SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L90)

<a id="rule-70f806c4d3236"></a> `SM80_Device_Syrk_cf64n_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L131)

<a id="rule-9030f8b8a2b2f"></a> `SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L90)

<a id="rule-a28d336594b66"></a> `SM80_Device_Syrk_cf64n_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L131)

<a id="rule-6ab0f7397741b"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L84)

<a id="rule-6dcb25cf1eccf"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L119)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
