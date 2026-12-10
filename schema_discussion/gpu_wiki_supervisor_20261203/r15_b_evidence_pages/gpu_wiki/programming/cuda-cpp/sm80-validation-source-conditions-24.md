# SM80 · 输入与测试条件（24）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5042a2666867b"></a> `SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-78a542579f3fc"></a> `SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-323fca28de102"></a> `SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-39ee246f8c712"></a> `SM80_Device_Symm_f64t_f64n_ls_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-7468f57f46948"></a> `SM80_Device_Symm_f64t_f64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-52636f620e62e"></a> `SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-fd17a200facbe"></a> `SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-a248585eb47ff"></a> `SM80_Device_Symm_f64t_f64n_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-a3fb07676eb15"></a> `SM80_Device_Symm_f64t_f64n_ls_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-0c83ffbc22ae9"></a> `SM80_Device_Symm_f64t_f64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-5b292c8eceae9"></a> `SM80_Device_Symm_f64t_f64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-dd8cdcd4d5e49"></a> `SM80_Device_Symm_f64t_f64n_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-2e5c716a1a396"></a> `SM80_Device_Symm_f64t_f64n_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-4a5f317e9ff56"></a> `SM80_Device_Symm_f64t_f64n_rs_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-0cec332a01a7d"></a> `SM80_Device_Symm_f64t_f64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L253)

<a id="rule-aba75e9ededd8"></a> `SM80_Device_Symm_f64t_f64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-c1541615c5f2a"></a> `SM80_Device_Symm_f64t_f64n_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-0c81d0c58fcac"></a> `SM80_Device_Symm_f64t_f64n_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-30779213c4662"></a> `SM80_Device_Symm_f64t_f64n_rs_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-8bba4b6542766"></a> `SM80_Device_Symm_f64t_f64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64n_tensor_op_f64_rs_sm80.cu#L253)

<a id="rule-edb4326592bf1"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-5b567e0970100"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-1a5a8082dc776"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-5c7dd838fe8ae"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-daa32c2572e06"></a> `SM80_Device_Symm_f64t_f64t_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-4e76c7873a3f0"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-fdb1ff161ad93"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-8a50adfcd52ba"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-760261f8fd365"></a> `SM80_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-fe7cafd98a540"></a> `SM80_Device_Symm_f64t_f64t_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-3f542a9e93840"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-bd4d976bdbb9d"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-b04e833fcb3dc"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-58e8255770c0d"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-066e49c2e3e0c"></a> `SM80_Device_Symm_f64t_f64t_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L253)

<a id="rule-bb94ee16a38c0"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-b026d483a8a3a"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-4bdc4be15bd2c"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-25ce8fd213668"></a> `SM80_Device_Symm_f64t_f64t_rs_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-4c7b5f983a5b2"></a> `SM80_Device_Symm_f64t_f64t_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64t_f64t_tensor_op_f64_rs_sm80.cu#L253)

<a id="rule-78a21f602edb0"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L95)

<a id="rule-cf428ea028597"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L134)

<a id="rule-5267c2f6bcb51"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L173)

<a id="rule-11c40e9b5312b"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L212)

<a id="rule-9031cfbf14909"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L251)

<a id="rule-2c1475a97d5e3"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L290)

<a id="rule-ff5ce6fcda51c"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L329)

<a id="rule-a260a9d632cd5"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L368)

<a id="rule-95803bb566e6e"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L407)

<a id="rule-21cc1aef33efb"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L446)

<a id="rule-908906250869b"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L485)

<a id="rule-8cb332b5ac2de"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L95)

<a id="rule-10c95b00d9b99"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L134)

<a id="rule-5a83acfc67da0"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L173)

<a id="rule-80faac275f12c"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L212)

<a id="rule-d2f33c3940c9a"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L251)

<a id="rule-1493d4d61f7d9"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L290)

<a id="rule-e559c3669e5df"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L329)

<a id="rule-3ea88162525f5"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L368)

<a id="rule-b4b3009be40ff"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L407)

<a id="rule-65c22f272fcc9"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L446)

<a id="rule-864a57b120082"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L485)

<a id="rule-83fd94d30c6be"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L93)

<a id="rule-4099f3b8ba0d3"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L128)

<a id="rule-0012d2f5f9b7e"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L164)

<a id="rule-d19532a5604ce"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L201)

<a id="rule-b7a2c59ee5495"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L236)

<a id="rule-a19846f60b91c"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L272)

<a id="rule-eb0249da9e47e"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L93)

<a id="rule-d1c2c41fa9033"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L128)

<a id="rule-63bf723ff2fe1"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L164)

<a id="rule-0c31ccce82f70"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L201)

<a id="rule-0884a36fe2444"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L236)

<a id="rule-ab75b28ed604a"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L272)

<a id="rule-78bf2f83a59ee"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L95)

<a id="rule-8b01f40f6e90a"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L134)

<a id="rule-288a973488e35"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L173)

<a id="rule-ad8a7e514944e"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L212)

<a id="rule-073f430765780"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L251)

<a id="rule-31711bcdfd011"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L290)

<a id="rule-bfc7119126372"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L329)

<a id="rule-4caef865230ce"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L368)

<a id="rule-2c24cab8ce26f"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L407)

<a id="rule-e4e62a3502ca1"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L446)

<a id="rule-77c3bfa2459c6"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L485)

<a id="rule-2414a9523874d"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L95)

<a id="rule-dadde8140bd8d"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L134)

<a id="rule-02c0a7abe96d7"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L173)

<a id="rule-1e5bc52271842"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L212)

<a id="rule-b6b45c7cf24f0"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L251)

<a id="rule-b4294df9182e3"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L290)

<a id="rule-241ab3b98394f"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L329)

<a id="rule-eb9bc26ce5785"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L368)

<a id="rule-375f69edfe093"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L407)

<a id="rule-a43d5d80270ab"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L446)

<a id="rule-cefd3ec5a0238"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L485)

<a id="rule-0700a7ae339ae"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L91)

<a id="rule-1d8d74339d7ac"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L134)

<a id="rule-2f48e2b119aa5"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L175)

<a id="rule-3b991757c78f9"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L216)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
