# SM90 · 输入与测试条件（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-807cf44997fde"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L201)

<a id="rule-f3497ea0e6d4b"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L97)

<a id="rule-2ef317880ab0a"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L139)

<a id="rule-f84a61bfc45f9"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L181)

<a id="rule-c16f95f8f1142"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L223)

<a id="rule-fb3f1b975b502"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L265)

<a id="rule-6ea238a3f6ceb"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L307)

<a id="rule-1675d0708f36c"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L349)

<a id="rule-3c238d5169053"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L391)

<a id="rule-4ed583e420669"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L435)

<a id="rule-b81a82b27fe47"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L477)

<a id="rule-90875edc83f52"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L519)

<a id="rule-4e62a38eed26d"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L561)

<a id="rule-54779a1a8acda"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L97)

<a id="rule-d1ed9ad2b6eb4"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L139)

<a id="rule-3ac3455e58fb9"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L181)

<a id="rule-568860f397a44"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L223)

<a id="rule-5f68126831c80"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L265)

<a id="rule-76f407aa4f960"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L307)

<a id="rule-cd8b8795f4e33"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L349)

<a id="rule-fac6b4e2b38bf"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L391)

<a id="rule-37a514c1b04e9"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L435)

<a id="rule-a689020f1982f"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L477)

<a id="rule-ed1f25906c659"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L519)

<a id="rule-ec47e917790a2"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32_4x2x1_auto_schedule`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L561)

<a id="rule-6ec1c4b497fe1"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L1010)

<a id="rule-01418b025e189"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L1010)

<a id="rule-7b9efe77884a0"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L102)

<a id="rule-534ffc80c8d06"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L150)

<a id="rule-9355d0de9997f"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L202)

<a id="rule-349b564e10060"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L250)

<a id="rule-0cfa7b862630a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L302)

<a id="rule-6cb06501d17d0"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L350)

<a id="rule-8f4908b11b08c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L402)

<a id="rule-35c44a39f4e91"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L450)

<a id="rule-5a1659f7dcedd"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L502)

<a id="rule-aacd9bd3d8b74"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L550)

<a id="rule-2eb20fc1a7eba"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L102)

<a id="rule-dd4793379ae82"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L150)

<a id="rule-7db91de6188bd"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L202)

<a id="rule-61e8694459ac9"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L250)

<a id="rule-51d5b17bb4b60"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L302)

<a id="rule-0d72c02a50647"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L350)

<a id="rule-e52afc191daea"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L402)

<a id="rule-9b798bfc150ea"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L450)

<a id="rule-5e84a3afaa946"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L502)

<a id="rule-2bfce72e867cc"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 0.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L550)

<a id="rule-8335c6e01fab3"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L1011)

<a id="rule-31d6d458260a8"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_stream_k_epilogue / 256x128x64_2x2x1_BiasF32_ReLU`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L1011)

<a id="rule-e46f871cbbfd4"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L103)

<a id="rule-c532aa740069d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L151)

<a id="rule-0850a3657cced"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L203)

<a id="rule-7f63ebabc7ed6"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L251)

<a id="rule-87d4eb6523d1e"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L303)

<a id="rule-1d96ab3274f70"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L351)

<a id="rule-2267a6301fd1b"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L403)

<a id="rule-46e34ac869cd5"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L451)

<a id="rule-3f1b7dd4f5ee6"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L503)

<a id="rule-7f6f917b6c4b3"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L551)

<a id="rule-4f8ee36abecb7"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L103)

<a id="rule-718df7749f297"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L151)

<a id="rule-6c958a1c45977"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L203)

<a id="rule-faa46bcbab2de"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L251)

<a id="rule-fa18f47d6bb94"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L303)

<a id="rule-9774401435043"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L351)

<a id="rule-2aa41230aa3ab"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L403)

<a id="rule-e8fffed448ef6"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L451)

<a id="rule-594f3397e0554"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L503)

<a id="rule-b046c1d4940bd"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 256x128x128_2x4x1_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>(1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L551)

<a id="rule-de3524fd5ee7a"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x192x64_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L130)

<a id="rule-c6565f46ed7dd"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x192x64_2x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L206)

<a id="rule-fa241f00006e6"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x192x64_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L130)

<a id="rule-236d70442e196"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x192x64_2x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L206)

<a id="rule-5020e04bf600a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L97)

<a id="rule-1974cfab1cfa0"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L140)

<a id="rule-ae0f8b122955b"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_bias_bf16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L184)

<a id="rule-7a5d01e888d61"></a> `SM90_Device_Gemm_e5m2t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L227)

<a id="rule-5e2ccf369bcad"></a> `SM90_Device_Gemm_e4m3t_e5m2n_bf16n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L270)

<a id="rule-8432ef0f96f9f"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L314)

<a id="rule-916edfffe7c8a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L357)

<a id="rule-2bbd29608c3b4"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L401)

<a id="rule-1e1e342588c7e"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L444)

<a id="rule-026566f508c5f"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L97)

<a id="rule-9916d086d754a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L140)

<a id="rule-4b453dac709be"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_bias_bf16_relu`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L184)

<a id="rule-1eff9daecd197"></a> `SM90_Device_Gemm_e5m2t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L227)

<a id="rule-24784bfae31e1"></a> `SM90_Device_Gemm_e4m3t_e5m2n_bf16n_tensor_op_gmma_f32 / 64x128x128`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L270)

<a id="rule-f2309443014fb"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L314)

<a id="rule-b2c232f50619c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L357)

<a id="rule-184c684345279"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L401)

<a id="rule-38a2a747ffc81"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L444)

<a id="rule-97e1db43b344a"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L100)

<a id="rule-87bab5c635a90"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_1x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L146)

<a id="rule-658e264fe6e40"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L196)

<a id="rule-1ed1f639ad2b9"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L242)

<a id="rule-3cb2b7f65c0c6"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L292)

<a id="rule-9b478ac89ccee"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_1x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L338)

<a id="rule-3ec83058e6128"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L388)

<a id="rule-ca4038b106da5"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 256x128x128_4x1x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L434)

<a id="rule-8a8b69cad5ecf"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_2x4x1`。测试驱动 `test::gemm::device::TestAllBiasElementwise<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L484)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
