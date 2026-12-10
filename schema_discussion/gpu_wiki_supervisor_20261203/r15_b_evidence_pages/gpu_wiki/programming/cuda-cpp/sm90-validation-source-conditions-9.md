# SM90 · 输入与测试条件（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b12c853db6f99"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L392)

<a id="rule-fa6770a08bb7e"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L433)

<a id="rule-7d2c91fd63987"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_4x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L474)

<a id="rule-9a129b2846689"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L519)

<a id="rule-2e81d336243d2"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L560)

<a id="rule-cb0f0159e71c6"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L601)

<a id="rule-b78f5b16f2bc7"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_1x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L642)

<a id="rule-4418c8053be29"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L687)

<a id="rule-56254f08b00db"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L728)

<a id="rule-32c6ff28cbc0f"></a> `SM90_Device_Gemm_f16n_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L769)

<a id="rule-59f0593e2683a"></a> `SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x64_2x4x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L810)

<a id="rule-ee4901161ce6c"></a> `SM90_Device_Gemm_f16t_f16n_f16n_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 256x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L849)

<a id="rule-1a8538e70fa7c"></a> `SM90_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 256x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L888)

<a id="rule-ff2d1b4f1a695"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L927)

<a id="rule-d28b64b2db8fb"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 128x128x64_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L966)

<a id="rule-986e8e36387bc"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L93)

<a id="rule-37c24bdd26c66"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L130)

<a id="rule-fd902d862299d"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L93)

<a id="rule-f1d481fd52c01"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L130)

<a id="rule-be8bf11d506e8"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L93)

<a id="rule-47266918cbea2"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L130)

<a id="rule-5a379b6403c17"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L167)

<a id="rule-7a49b01771c7d"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L93)

<a id="rule-168dcc38aca45"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L130)

<a id="rule-be269d4d35f11"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L167)

<a id="rule-48d9d45d179b0"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L93)

<a id="rule-81b2636fe69f1"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L130)

<a id="rule-a161fa0909360"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L167)

<a id="rule-816346eff7905"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L93)

<a id="rule-5b20bafc0d4e9"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L130)

<a id="rule-6dbdfcca606f3"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L167)

<a id="rule-123e613dc65d8"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L93)

<a id="rule-e2fe8feb9c07e"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L130)

<a id="rule-96df767677f4e"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L167)

<a id="rule-91f4b440113e7"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L93)

<a id="rule-1afac453b3977"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L130)

<a id="rule-f97850c8e86f4"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L167)

<a id="rule-b2b8f881dc5e7"></a> `SM90_Device_Gemm_bf16t_bf16t_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L92)

<a id="rule-78a5dd16808db"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L129)

<a id="rule-d77c052f42511"></a> `SM90_Device_Gemm_bf16n_bf16t_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L166)

<a id="rule-93715ce152214"></a> `SM90_Device_Gemm_bf16n_bf16n_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L203)

<a id="rule-8a2c281e6709d"></a> `SM90_Device_Gemm_bf16t_bf16t_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L92)

<a id="rule-70b0c50b7aa3a"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L129)

<a id="rule-f3ac36eec5b0a"></a> `SM90_Device_Gemm_bf16n_bf16t_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L166)

<a id="rule-8e1758770d0d3"></a> `SM90_Device_Gemm_bf16n_bf16n_bf16n_tensor_op_gmma_f32 / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L203)

<a id="rule-aa0d772ff0bf7"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L95)

<a id="rule-528bac18990c4"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L132)

<a id="rule-cdab285fd6360"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L171)

<a id="rule-9637b400098b6"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L208)

<a id="rule-3b2f690446fe1"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L247)

<a id="rule-3af912a31ce01"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L284)

<a id="rule-624aea5f489f5"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L323)

<a id="rule-99dd03b2ca81d"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L360)

<a id="rule-dd136170dcd74"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L95)

<a id="rule-f00f4883567e6"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L132)

<a id="rule-45cb2d7d08ce3"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L171)

<a id="rule-77b06ba8b6119"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L208)

<a id="rule-67ce0848ec58a"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L247)

<a id="rule-3ca7b2086be3a"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L284)

<a id="rule-bda313570481e"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L323)

<a id="rule-33722f9ab4da3"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32 / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L360)

<a id="rule-eecf6f75e8d02"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L95)

<a id="rule-e3231e2ac419c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L130)

<a id="rule-1ff8150028321"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L166)

<a id="rule-0ad3785d7b28b"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L205)

<a id="rule-232379bbfeacc"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L242)

<a id="rule-5758b89eb2839"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L279)

<a id="rule-5db4eecb4becf"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L318)

<a id="rule-10d89ab74c56d"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L355)

<a id="rule-46eff5b4fb971"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L392)

<a id="rule-4800f41796f78"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L431)

<a id="rule-4b9ba24885e8f"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L468)

<a id="rule-f501d18130884"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L505)

<a id="rule-89ecd431f3e32"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L95)

<a id="rule-0a8b7c95943a8"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L130)

<a id="rule-38748c27ad3fb"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L166)

<a id="rule-b24b048343dcf"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L205)

<a id="rule-f6feb4bf7bf9e"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L242)

<a id="rule-3d4cb00a3cd20"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L279)

<a id="rule-84b89e8c1972a"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L318)

<a id="rule-dc19f23c9de05"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L355)

<a id="rule-95b5a5bf7f0b1"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L392)

<a id="rule-afcddb7b6254b"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L431)

<a id="rule-e66f7893d839f"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L468)

<a id="rule-48231db5f588b"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized / 64x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L505)

<a id="rule-f8e2970d9d6bd"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L95)

<a id="rule-f2d1450f3ffb1"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L130)

<a id="rule-21c70855b6e76"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L166)

<a id="rule-14d5c363e628a"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L205)

<a id="rule-de7bc9ccbf933"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L242)

<a id="rule-f12aadffb2d96"></a> `SM90_Device_Gemm_f16t_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L279)

<a id="rule-8b4f96730f468"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L318)

<a id="rule-ef78c9eefe739"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L355)

<a id="rule-30d5765e85ec7"></a> `SM90_Device_Gemm_f16n_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L392)

<a id="rule-8eb71d4c9a366"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L431)

<a id="rule-07d347ad407e8"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L468)

<a id="rule-551a28add9278"></a> `SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L505)

<a id="rule-b5a0ace36b4bc"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L95)

<a id="rule-f96b626052f44"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L130)

<a id="rule-c83605653049a"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L166)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
