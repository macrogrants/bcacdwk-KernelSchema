# SM80 · 输入与测试条件（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c53937fe280ed"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L154)

<a id="rule-a1eb839ab4183"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L189)

<a id="rule-3a9a8a9503c31"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L224)

<a id="rule-f1ad084670f67"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L257)

<a id="rule-4f0d30384fd83"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L290)

<a id="rule-5a6572b9932fa"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L325)

<a id="rule-0cbbb729728fd"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L360)

<a id="rule-2f718c2542a37"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L396)

<a id="rule-682aebd6201a5"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L431)

<a id="rule-0ceff8db50108"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L466)

<a id="rule-09fd4dbc929d6"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L501)

<a id="rule-8bbe906a70cc7"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L536)

<a id="rule-153e87730189e"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L84)

<a id="rule-c79ba7a163361"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L119)

<a id="rule-ed3388f0a6083"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L154)

<a id="rule-07ffb4236344b"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L189)

<a id="rule-0ec76a665a375"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L224)

<a id="rule-c13f5465685b8"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L257)

<a id="rule-e884f9fde92d8"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L290)

<a id="rule-ca4d7da556d30"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L325)

<a id="rule-68bcca6dea13c"></a> `SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L360)

<a id="rule-061191dafe517"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L396)

<a id="rule-c844ae6c3e0ec"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L431)

<a id="rule-07bc66b01371f"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L466)

<a id="rule-764257c45e037"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L501)

<a id="rule-ee9edc35fae90"></a> `SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L536)

<a id="rule-f791966458323"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L84)

<a id="rule-03c94f29706b7"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L119)

<a id="rule-0c87f535f80d7"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L154)

<a id="rule-1d9282eabcc4f"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L189)

<a id="rule-25fa603536951"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L224)

<a id="rule-653e5c8af769b"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L257)

<a id="rule-86e9a569cd6a8"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L290)

<a id="rule-18fe57f623496"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L325)

<a id="rule-6ee24e6f15f22"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L360)

<a id="rule-6460c9f065c58"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L396)

<a id="rule-fd5f0549ea9b1"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L431)

<a id="rule-29e682af2d79b"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L466)

<a id="rule-57fbf6b58f68f"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L501)

<a id="rule-73fbc997a2998"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L536)

<a id="rule-1062b9c46563c"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L84)

<a id="rule-08a1f20313ced"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L119)

<a id="rule-f99731e0e3d7e"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L154)

<a id="rule-fa114ca404142"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L189)

<a id="rule-f29013e563a7d"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L224)

<a id="rule-72b63a6a03163"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L257)

<a id="rule-c098b779829cb"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L290)

<a id="rule-8542cf59db308"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L325)

<a id="rule-0f1550dc53cf1"></a> `SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L360)

<a id="rule-4fcd9f7f1cb32"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L396)

<a id="rule-b95e111d9eeda"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L431)

<a id="rule-c8f8c4103de60"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L466)

<a id="rule-17a03c87b520b"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L501)

<a id="rule-00af7c080f6d4"></a> `SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L536)

<a id="rule-a5ce94fa0c144"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L84)

<a id="rule-d6f271af2a8c3"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L121)

<a id="rule-5221b7ab06a81"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L158)

<a id="rule-3a6c0d4d41a1a"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L195)

<a id="rule-80becf8a38456"></a> `SM80_Device_Syrk_f64n_f64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L232)

<a id="rule-0994410a0a2d3"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L84)

<a id="rule-5cc274fc8e654"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L121)

<a id="rule-44cb4d6d0cb89"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L158)

<a id="rule-eb12d2ae720ae"></a> `SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L195)

<a id="rule-de59d47ad0aa9"></a> `SM80_Device_Syrk_f64n_f64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L232)

<a id="rule-7c7a634afc3d1"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L84)

<a id="rule-3f1598b6aafcc"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L119)

<a id="rule-30b6ebb6c768e"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L154)

<a id="rule-bcf57980795c5"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L189)

<a id="rule-357d1cc5d8b9f"></a> `SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L224)

<a id="rule-c98b5ddc02f88"></a> `SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L260)

<a id="rule-1cc17c55ba543"></a> `SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L296)

<a id="rule-76282789e27d6"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L84)

<a id="rule-7ed37890545e9"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L119)

<a id="rule-7251c29f10cb0"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L154)

<a id="rule-bddf50de94061"></a> `SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L189)

<a id="rule-c3f05367f6cea"></a> `SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L224)

<a id="rule-0772e32c6466b"></a> `SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L260)

<a id="rule-c4de6901b9d8e"></a> `SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L296)

<a id="rule-d1cebfb271b8a"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L84)

<a id="rule-6354ea9e9612f"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L119)

<a id="rule-4ba16371cb00e"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L154)

<a id="rule-9f86d2f672742"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L189)

<a id="rule-65577de772b93"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L224)

<a id="rule-f5d71c867ffb2"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L257)

<a id="rule-47c9e5706bdda"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L290)

<a id="rule-db20e01128054"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L325)

<a id="rule-bf89e0398acea"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L360)

<a id="rule-14281ac0ae2d9"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L396)

<a id="rule-7efb395b3acc0"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L431)

<a id="rule-2a1003724bea7"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L466)

<a id="rule-3c02f8f47c34b"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L501)

<a id="rule-6686a0d760e03"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L536)

<a id="rule-d1f7a1a0aecda"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L84)

<a id="rule-1f932c2f4c437"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L119)

<a id="rule-a84731b3ef5b0"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L154)

<a id="rule-9d851503dceef"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L189)

<a id="rule-6507cf029d589"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L224)

<a id="rule-149c2358c8906"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L257)

<a id="rule-b499419176ec8"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L290)

<a id="rule-167425fb244a6"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L325)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
