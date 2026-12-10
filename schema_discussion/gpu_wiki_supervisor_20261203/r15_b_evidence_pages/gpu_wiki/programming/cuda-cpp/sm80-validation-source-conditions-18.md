# SM80 · 输入与测试条件（18）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-55127e4185423"></a> `SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L360)

<a id="rule-10959d02f0fc7"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L396)

<a id="rule-a9a19c5b082bc"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L431)

<a id="rule-843e7066a85e0"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L466)

<a id="rule-756d928fe1796"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L501)

<a id="rule-10eb800975cd1"></a> `SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L536)

<a id="rule-66fe9fb59f6e6"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L84)

<a id="rule-2e4a5be506c64"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L119)

<a id="rule-e0e0d107a6fa9"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L154)

<a id="rule-76a860f0a054e"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L189)

<a id="rule-cc8fc9d5f3a08"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L224)

<a id="rule-de966bbd5e8ea"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L257)

<a id="rule-a4fadd673dcde"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L290)

<a id="rule-af8535ecad9c7"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L325)

<a id="rule-5a83593ca9512"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L360)

<a id="rule-36678b6b08439"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L396)

<a id="rule-1ffaa9b418151"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L431)

<a id="rule-53f8008f85d3c"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L466)

<a id="rule-89664c48c171b"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L501)

<a id="rule-b8f85691fcdea"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L536)

<a id="rule-67d892588bdec"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L84)

<a id="rule-60b8afd3163e9"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L119)

<a id="rule-371e3e4c9144c"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L154)

<a id="rule-75d79a04c6d11"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L189)

<a id="rule-cdffe2bdf84c7"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L224)

<a id="rule-d6910915f0ac2"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L257)

<a id="rule-77403c659e6b3"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L290)

<a id="rule-f5d7cd2098b4a"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L325)

<a id="rule-8477067ae9c03"></a> `SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L360)

<a id="rule-0b12514260aba"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L396)

<a id="rule-429ad49f4b3b2"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L431)

<a id="rule-df5feb47ec431"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L466)

<a id="rule-6992543d11712"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L501)

<a id="rule-5950cc592a1a0"></a> `SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L536)

<a id="rule-973f0a6cf104b"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L68)

<a id="rule-56dc1fbe7e7dd"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L87)

<a id="rule-efb9cbf993203"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L105)

<a id="rule-75d45798158a4"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L123)

<a id="rule-5952c66023e43"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L141)

<a id="rule-386febe1980d1"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L159)

<a id="rule-730fd9d7b1422"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L177)

<a id="rule-bc9c5bc0d6898"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L195)

<a id="rule-29cabb82886ab"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L213)

<a id="rule-ffc998dc66aa7"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L231)

<a id="rule-9100e17a37e5d"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L249)

<a id="rule-fac79fde58afc"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L267)

<a id="rule-6c597dcccf260"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L68)

<a id="rule-05deba0d26181"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L87)

<a id="rule-c61014f484116"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L105)

<a id="rule-bbec17055aa21"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L123)

<a id="rule-580e5d036459e"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L141)

<a id="rule-d52cc38907263"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L159)

<a id="rule-91b46fb34341a"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L177)

<a id="rule-43a8897c5af3d"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L195)

<a id="rule-5d41960844541"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L213)

<a id="rule-fad4e551cbe3b"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L231)

<a id="rule-1a0442c0b7412"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L249)

<a id="rule-704baf715e3f8"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L267)

<a id="rule-34227375ff285"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L69)

<a id="rule-4dd069c29be7f"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L87)

<a id="rule-e30d01cd569c5"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L105)

<a id="rule-2dc162297043b"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L123)

<a id="rule-e3c4e71fb6bd9"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L141)

<a id="rule-4ec3e9805343f"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L160)

<a id="rule-3f9b309e4ef99"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L178)

<a id="rule-746345a8c3d33"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L196)

<a id="rule-83ebc35dd4407"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L214)

<a id="rule-fca40e5278157"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L232)

<a id="rule-d41cacee9fa30"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L250)

<a id="rule-b8bd499761078"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L268)

<a id="rule-e1c0ae605d0f1"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L69)

<a id="rule-db2714d868fa6"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L87)

<a id="rule-c7fb1a7fa4fd9"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L105)

<a id="rule-9813d854a3cd4"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L123)

<a id="rule-99647414b2b91"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L141)

<a id="rule-25e199143f35c"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L160)

<a id="rule-de8540db9c31b"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L178)

<a id="rule-8bab9ffd41b83"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L196)

<a id="rule-44092701df2f5"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L214)

<a id="rule-a274026e93e1c"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L232)

<a id="rule-b9c95b30ed024"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L250)

<a id="rule-eb37bca7b81cb"></a> `SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L268)

<a id="rule-af6cba1e8c671"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L68)

<a id="rule-40f17a883effa"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L86)

<a id="rule-6d3d4be7f4a5d"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L104)

<a id="rule-8e6ee5ab7c876"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L122)

<a id="rule-76a1b66378c1f"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L140)

<a id="rule-d3d4fc93eb2af"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L159)

<a id="rule-f54000d7c6a37"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L177)

<a id="rule-fc5788977d86b"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L195)

<a id="rule-f8f0e6b862fee"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L213)

<a id="rule-a22e6f6782dbf"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L231)

<a id="rule-ba353fe8824fd"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L249)

<a id="rule-b1b266b8ddff8"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L267)

<a id="rule-b93ebb015a26b"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L68)

<a id="rule-d2a31d6693aba"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L86)

<a id="rule-444130ea82f98"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L104)

<a id="rule-857559f8081ff"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L122)

<a id="rule-0bd49af760f4f"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L140)

<a id="rule-b20849a2c64f1"></a> `SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L159)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
