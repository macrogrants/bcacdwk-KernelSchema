# SM90 · 输入与测试条件（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-dd806e10c0f05"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L530)

<a id="rule-f6505892e8fce"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L100)

<a id="rule-ce73c974d1166"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L146)

<a id="rule-d01e27c26f517"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L196)

<a id="rule-2295ffcf0e641"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L242)

<a id="rule-d6c9713a2fd66"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L292)

<a id="rule-21ceea62dd707"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L338)

<a id="rule-0c3196b492cad"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L388)

<a id="rule-e2b4a9b2c0e00"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L434)

<a id="rule-436f7802087d1"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L484)

<a id="rule-313347f82a8bc"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L530)

<a id="rule-074c941f4e50c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L130)

<a id="rule-391d5b8bccf93"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_2x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L206)

<a id="rule-e6d48683fd053"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L130)

<a id="rule-b0d2f61cdd9de"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_2x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L206)

<a id="rule-944b6a24a0f9f"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L97)

<a id="rule-46ed3b0a4eebe"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_bias_f32`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L140)

<a id="rule-78d3f7b4bcbd6"></a> `SM90_Device_Gemm_e5m2t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L183)

<a id="rule-a6678cbf12f36"></a> `SM90_Device_Gemm_e4m3t_e5m2n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L226)

<a id="rule-47f44991fe0ba"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L270)

<a id="rule-55db2bf56a3dc"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L314)

<a id="rule-d49c01c1d2693"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L358)

<a id="rule-40572be13ef4e"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L402)

<a id="rule-e39c7d2c94ee2"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L97)

<a id="rule-b4ea8905f017c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_bias_f32`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L140)

<a id="rule-e389e158ca45c"></a> `SM90_Device_Gemm_e5m2t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L183)

<a id="rule-d243d8f9562cd"></a> `SM90_Device_Gemm_e4m3t_e5m2n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L226)

<a id="rule-b57b97aabe771"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L270)

<a id="rule-fd18efa25a93a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L314)

<a id="rule-36260866a5be5"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L358)

<a id="rule-9e9340babf5d7"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L402)

<a id="rule-39d3aa3b2fe71"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L97)

<a id="rule-42861c2cd9709"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_bias_f32`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L140)

<a id="rule-024ab35ed115a"></a> `SM90_Device_Gemm_e5m2t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L183)

<a id="rule-dfec4312334c7"></a> `SM90_Device_Gemm_e4m3t_e5m2n_f32n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L226)

<a id="rule-ae9f38a591ecc"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L270)

<a id="rule-c6d9adae1dab3"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L314)

<a id="rule-df6318e04f81e"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L358)

<a id="rule-d05f685d2b15f"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L402)

<a id="rule-ccc7c83bed455"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L102)

<a id="rule-7fca443f3cf1d"></a> `SM90_Device_Gemm_e5m2t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L145)

<a id="rule-559e47b36f062"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L188)

<a id="rule-4286ab591bd05"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L232)

<a id="rule-d2396da2c658d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L276)

<a id="rule-66cca98b693cd"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L320)

<a id="rule-53f63aa107b1c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L364)

<a id="rule-101ea87da4aef"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L411)

<a id="rule-e06c5c9adf70e"></a> `SM90_Device_Gemm_e5m2t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L454)

<a id="rule-91b8a00e40cba"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e5m2n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L497)

<a id="rule-f0bafff82a44e"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L541)

<a id="rule-c71024e5feaf9"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L585)

<a id="rule-4f8c0311f5797"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L629)

<a id="rule-4679b136d5fd0"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L673)

<a id="rule-bd7d622a8eed6"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_persistent`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L717)

<a id="rule-6d9f041f5d427"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_non_warpspecialized`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L761)

<a id="rule-319d633176736"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_e4m3`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L811)

<a id="rule-f0ec28466b943"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_persistent_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L856)

<a id="rule-301daa609c29c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L897)

<a id="rule-f31b959d7da1c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_bias_bf16`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L945)

<a id="rule-cbbd7f9445deb"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_bias_bf16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L993)

<a id="rule-0eb20b1732c22"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_f16_bias_f16`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1049)

<a id="rule-29547c25da23c"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_f16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1101)

<a id="rule-d30731c8cb20e"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_f16_bias_f16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1149)

<a id="rule-22e06d3e9e851"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L102)

<a id="rule-15cec3c4a9d43"></a> `SM90_Device_Gemm_e5m2t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L145)

<a id="rule-7a3fb8909ce47"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L188)

<a id="rule-62dbf94cb165d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L232)

<a id="rule-57bd4488ce835"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L276)

<a id="rule-518725566a65b"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L320)

<a id="rule-d9ed3f3feddf5"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L364)

<a id="rule-c8105d4c8e20a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L411)

<a id="rule-8c797acf44d0d"></a> `SM90_Device_Gemm_e5m2t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L454)

<a id="rule-cc19601f14f64"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e5m2n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L497)

<a id="rule-e421f219e497a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L541)

<a id="rule-863b314af2b4e"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L585)

<a id="rule-f1eeb7ca0ddbe"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L629)

<a id="rule-f59c227aecb26"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L673)

<a id="rule-0f96a4e7bc57a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_persistent`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L717)

<a id="rule-c72051ef6e7a2"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_non_warpspecialized`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L761)

<a id="rule-5617a660c704d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_e4m3`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L811)

<a id="rule-4ab2402fc5d37"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_persistent_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L856)

<a id="rule-a186267680620"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e5m2n_tensor_op_gmma_f32 / 64x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L897)

<a id="rule-4659ebb25c4bd"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_bias_bf16`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L945)

<a id="rule-bf5e6a39e795f"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_bias_bf16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L993)

<a id="rule-452e579e4c713"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_f16_bias_f16`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1049)

<a id="rule-f46c049aa539f"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_f16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1101)

<a id="rule-b4b213d5e3abe"></a> `SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_f16_bias_f16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1149)

<a id="rule-f397ec9efe232"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 32x32x16_16x16x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L81)

<a id="rule-af76c35d441fe"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 64x64x16_32x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L115)

<a id="rule-a78ba1b7f0399"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 128x64x16_64x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L149)

<a id="rule-490ee5daf9d28"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 64x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L183)

<a id="rule-043bb5b6a969c"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 128x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L217)

<a id="rule-8ae70d882d0e5"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 32x32x16_16x16x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L81)

<a id="rule-cc0b751ba63b8"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 64x64x16_32x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L115)

<a id="rule-c4906b6618d2a"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 128x64x16_64x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L149)

<a id="rule-5754d2539ee91"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 64x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L183)

<a id="rule-78c963a2852fc"></a> `SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64 / 128x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L217)

<a id="rule-3b62b868d25e1"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 32x32x16_16x16x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L81)

<a id="rule-79220e7c69e5f"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 64x64x16_32x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L116)

<a id="rule-ac99a8f77fd5d"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 64x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L150)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
