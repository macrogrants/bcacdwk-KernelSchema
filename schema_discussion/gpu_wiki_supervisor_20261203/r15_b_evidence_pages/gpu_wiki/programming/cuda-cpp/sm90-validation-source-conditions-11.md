# SM90 · 输入与测试条件（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3df056fa524a0"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L205)

<a id="rule-857b00b1881b1"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L245)

<a id="rule-18ec1b764be79"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L282)

<a id="rule-2afba1f2af745"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L319)

<a id="rule-ecad148e6b721"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L356)

<a id="rule-056cd58c095c6"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L397)

<a id="rule-8513892e3b09b"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L434)

<a id="rule-d9a930bce4098"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L471)

<a id="rule-bc441820f9f4e"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L508)

<a id="rule-48b28bb505b96"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L549)

<a id="rule-f8ef269801c09"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L586)

<a id="rule-a2d079ae7175e"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L623)

<a id="rule-ae9d2d79053eb"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L660)

<a id="rule-ea4b37954ecb7"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L96)

<a id="rule-7cfa650e02d8e"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L136)

<a id="rule-c2a67cfd696a3"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L177)

<a id="rule-27030556fa6a6"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L216)

<a id="rule-886e513b65694"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L255)

<a id="rule-d57acbc30a6d9"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L294)

<a id="rule-185f3f73a7024"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L336)

<a id="rule-d66c88ca6cd2e"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L375)

<a id="rule-923fda389ff61"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L414)

<a id="rule-754dadda268ae"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L453)

<a id="rule-6d693607fe669"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L496)

<a id="rule-2d44e13530773"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L535)

<a id="rule-45ce94893ab39"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L574)

<a id="rule-47ee1415ca165"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L613)

<a id="rule-42af50258f0b1"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L656)

<a id="rule-6a9dc71338777"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L695)

<a id="rule-b1701d04f9e66"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L734)

<a id="rule-b4f1a1a405ab4"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L773)

<a id="rule-b6b1196fb11e0"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L96)

<a id="rule-7bc92f32ee5aa"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L136)

<a id="rule-09073d0c41fc8"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L177)

<a id="rule-7018883e8c37c"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L216)

<a id="rule-8be96e5457f47"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L255)

<a id="rule-d2d8218f6731d"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L294)

<a id="rule-f0ab8665509a4"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L336)

<a id="rule-aa28142fdd6a4"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L375)

<a id="rule-58876ef364041"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L414)

<a id="rule-1293bf0ceda77"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L453)

<a id="rule-d2357fcf3638c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L496)

<a id="rule-e07f0b6ee4da4"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L535)

<a id="rule-b8e85b7009eaf"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L574)

<a id="rule-5659bbcccf354"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L613)

<a id="rule-26372b4cbe6e3"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L656)

<a id="rule-f10595847f65f"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L695)

<a id="rule-80219c04153bf"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L734)

<a id="rule-d841ffd2b40f9"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L773)

<a id="rule-22fded9a22247"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L96)

<a id="rule-dd60ef77aa072"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_2x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L138)

<a id="rule-63b2b0a5f17be"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L180)

<a id="rule-350a9b4d90a06"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L222)

<a id="rule-2b1b52c3eac90"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L265)

<a id="rule-7353ea7ac9b52"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L307)

<a id="rule-a63b5e5a15b83"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L349)

<a id="rule-c287f1b1adb7d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_4x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L391)

<a id="rule-e83826a14770e"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_1x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L433)

<a id="rule-42bfd2b97ebdf"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_2x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L475)

<a id="rule-2945921221442"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L517)

<a id="rule-336281719032f"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L559)

<a id="rule-ad0a5cd40a2fa"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L602)

<a id="rule-6485d13a643cd"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L644)

<a id="rule-34eaa00617adb"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L686)

<a id="rule-93782782569e4"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_4x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L728)

<a id="rule-8820524e51857"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L776)

<a id="rule-06e8a901c6b10"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L822)

<a id="rule-bcb73051f21e9"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f16_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L870)

<a id="rule-13889ab4fd28f"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f16_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L916)

<a id="rule-89e61bb4a39cc"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f32_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L964)

<a id="rule-7cb5ae52d755f"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f32_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L1010)

<a id="rule-607b158a57f36"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f32_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L1058)

<a id="rule-fe4ebb09cc447"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f32_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L1104)

<a id="rule-91500ae841a65"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L96)

<a id="rule-90823fc951bdd"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_2x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L138)

<a id="rule-cedbc34f65437"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L180)

<a id="rule-0daddf39de5b0"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L222)

<a id="rule-1ea286da32bf8"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L265)

<a id="rule-1eccf922d3d84"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L307)

<a id="rule-8ba065051a41c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L349)

<a id="rule-502f2d734ea39"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_4x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L391)

<a id="rule-f68b0306acd82"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_1x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L433)

<a id="rule-0e2716acb70d7"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_2x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L475)

<a id="rule-d29b6a837c17c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L517)

<a id="rule-1d76704151523"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L559)

<a id="rule-05c461463e268"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L602)

<a id="rule-22b3b5fbb969d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L644)

<a id="rule-2b305ce3b3401"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L686)

<a id="rule-ffb495e40bc55"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 128x128x64_4x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L728)

<a id="rule-abf4c3fc4fc80"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L776)

<a id="rule-2ffbf1301e38e"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f16_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L822)

<a id="rule-370e8392e65bb"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f16_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L870)

<a id="rule-e90050fa9b339"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f16_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L916)

<a id="rule-0ce4bb6d114d7"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f32_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L964)

<a id="rule-196f9fc12b751"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f32_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L1010)

<a id="rule-cb63835d258c8"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f32_persistent_Epilogue / 64x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L1058)

<a id="rule-aa80bd3d882cc"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f32_persistent_Epilogue / 128x64x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L1104)

<a id="rule-5ce148af7f5e8"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32 / 64x128x32_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L93)

<a id="rule-a0416e93aaa22"></a> `SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32 / 64x128x32_1x1x1_pingpong`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L128)

<a id="rule-5c288e1ff745c"></a> `SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32 / 128x128x32_1x1x1_cooperative`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L163)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
