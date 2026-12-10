# SM80 · 输入与测试条件（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-151a713f43a42"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L146)

<a id="rule-7585a8d7f0ff5"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x128x256_32x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L165)

<a id="rule-478014cde37ef"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x64x256_64x32x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L184)

<a id="rule-a4acc663168ee"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x64x256_32x32x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L203)

<a id="rule-b1928570ca2e9"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L222)

<a id="rule-d05ad103aaeb7"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L241)

<a id="rule-aadd7461f5cb4"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L260)

<a id="rule-83b15f3b1ec39"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L279)

<a id="rule-27ad84cc978e2"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L298)

<a id="rule-dbd3f2879577f"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L317)

<a id="rule-f35bcae50124e"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L336)

<a id="rule-f4d95819e302c"></a> `SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L355)

<a id="rule-4984138932d53"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L69)

<a id="rule-cad4c45a7946c"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L88)

<a id="rule-5646022623db9"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L108)

<a id="rule-c564d19d43c13"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x64x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L127)

<a id="rule-6ea2f4bc9db28"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L146)

<a id="rule-0631e4e2194a9"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x128x256_32x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L165)

<a id="rule-424d17ed7457f"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x256_64x32x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L184)

<a id="rule-bd27bcb889d19"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x256_32x32x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L203)

<a id="rule-247919c65f46c"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L222)

<a id="rule-0280e4608458b"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L241)

<a id="rule-22f00195f0d26"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L260)

<a id="rule-444083b5a5236"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L279)

<a id="rule-af3c95b45c8f1"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L298)

<a id="rule-65547fc287437"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L317)

<a id="rule-a0971f402331b"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L336)

<a id="rule-0416ae2efcdd0"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L355)

<a id="rule-9c0829f1ad7f3"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L69)

<a id="rule-371f999e090b7"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L88)

<a id="rule-c707a3197ea4e"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L108)

<a id="rule-3cdc11454ef31"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x64x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L127)

<a id="rule-ab4b8fe285478"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L146)

<a id="rule-1917830e54b7b"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x128x256_32x64x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L165)

<a id="rule-0fbb6227afcc8"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x256_64x32x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L184)

<a id="rule-0cce90e647bd8"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x256_32x32x256`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L203)

<a id="rule-0ad041404bfbb"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L222)

<a id="rule-b65a10f72c080"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L241)

<a id="rule-e119fc30c766c"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L260)

<a id="rule-a84e48dfc8589"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L279)

<a id="rule-b0d1c0019c747"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L298)

<a id="rule-c4ab379ab7403"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L317)

<a id="rule-414115c587948"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L336)

<a id="rule-0e1e8cab57ba2"></a> `SM80_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm80.cu#L355)

<a id="rule-f0002cc860241"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L69)

<a id="rule-a6c9b2ffbfc0f"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L88)

<a id="rule-a5f4264929346"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L108)

<a id="rule-d65b003e57ac4"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L127)

<a id="rule-4985b30fbc329"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L146)

<a id="rule-39edc1cea5a92"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L165)

<a id="rule-e47f478122497"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L184)

<a id="rule-7570d436a1e5e"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L203)

<a id="rule-8fcf3bc957e2b"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L222)

<a id="rule-b36ee00f4ff72"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L241)

<a id="rule-7ab217ee0dd66"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L260)

<a id="rule-b9f039bb67c63"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L279)

<a id="rule-581163ba6b77b"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L298)

<a id="rule-d17baeb5b873a"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L317)

<a id="rule-7066c5e3c77ab"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L336)

<a id="rule-2507e1d10ce29"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L355)

<a id="rule-501fb86f16d33"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L69)

<a id="rule-72035961c0811"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L88)

<a id="rule-a46bdd0378ad5"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L108)

<a id="rule-45e2711519684"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L127)

<a id="rule-63aed602005a6"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L146)

<a id="rule-a66e92f0e7387"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L165)

<a id="rule-8744b98e6599b"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L184)

<a id="rule-ff5795e4d4bc3"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L203)

<a id="rule-142be20807ab4"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L222)

<a id="rule-449198b21aa63"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L241)

<a id="rule-682d90a418050"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L260)

<a id="rule-9a636a5cab2cc"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L279)

<a id="rule-0575d08beeba2"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L298)

<a id="rule-8c88db5332e5b"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L317)

<a id="rule-1f7759cb4e86e"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L336)

<a id="rule-93850aa971866"></a> `SM80_Device_Gemm_s8t_s8n_s32n_tensor_op_s32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32n_tensor_op_s32_sm80.cu#L355)

<a id="rule-18a6f4252c34c"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L69)

<a id="rule-e87015bbe6ccf"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L88)

<a id="rule-cf0ed179315dc"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L108)

<a id="rule-3be06266ed63a"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L127)

<a id="rule-5a5d2dadf2280"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L146)

<a id="rule-43506deec8fa8"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L165)

<a id="rule-68e87e7396355"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L184)

<a id="rule-d282fd9a3ae2b"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L203)

<a id="rule-9e4e0236e06aa"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L222)

<a id="rule-685759726c696"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L241)

<a id="rule-5becee9f4d36e"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L260)

<a id="rule-5eefa88305527"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L279)

<a id="rule-0d546f5921757"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L298)

<a id="rule-72b00394299a1"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L317)

<a id="rule-e86e0a5e65f9d"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L336)

<a id="rule-dc579a0dab831"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L355)

<a id="rule-5a778cf9537b8"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L69)

<a id="rule-76cbfb803e645"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L88)

<a id="rule-7d09d21bb5693"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L108)

<a id="rule-f924f204ce6fd"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L127)

<a id="rule-36353b3a03b03"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L146)

<a id="rule-92d8a233e7737"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L165)

<a id="rule-e8735f9b278d1"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L184)

<a id="rule-ddfeb4bc1cd41"></a> `SM80_Device_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sm80.cu#L203)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
