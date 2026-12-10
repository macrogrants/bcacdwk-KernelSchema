# SM90 · 输入与测试条件（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9650b9fb5b9e9"></a> `SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32 / 128x128x32_1x1x1_cooperative_narrow_wgmma`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L207)

<a id="rule-fbdff7453897f"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32 / 64x128x32_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L93)

<a id="rule-5cfaacb888dd2"></a> `SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32 / 64x128x32_1x1x1_pingpong`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L128)

<a id="rule-ad08b3cbc18f3"></a> `SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32 / 128x128x32_1x1x1_cooperative`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L163)

<a id="rule-510a627a77d16"></a> `SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32 / 128x128x32_1x1x1_cooperative_narrow_wgmma`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L207)

<a id="rule-65e5468603250"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L484)

<a id="rule-39dd3a6d10a8b"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L520)

<a id="rule-b2cd10ba9a006"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L484)

<a id="rule-aaf6c3c01384c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L520)

<a id="rule-8919361e1fc98"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L442)

<a id="rule-d199c8727a2aa"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L478)

<a id="rule-a997429d635af"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L514)

<a id="rule-d7630573a66fb"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L550)

<a id="rule-db40d1120e4a2"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 128x56x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L587)

<a id="rule-4cc1f6bf825df"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 128x112x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L623)

<a id="rule-f4b53b6de7196"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L442)

<a id="rule-06144de213ab7"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L478)

<a id="rule-ce3f629ee529d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L514)

<a id="rule-2aed3133de0a5"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L550)

<a id="rule-f34a1940d0b41"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L442)

<a id="rule-d4f52a91fb7d9"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L478)

<a id="rule-6c952cf5ec603"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L514)

<a id="rule-98990baf1f329"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L550)

<a id="rule-fa424af72d483"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 128x56x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L587)

<a id="rule-f0b299f12b1bc"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 128x112x128_tma_epilogue_fp8_fast_accum`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L623)

<a id="rule-fb959cf2f429c"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1191)

<a id="rule-9db7d290336de"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1227)

<a id="rule-76b4412c4d1e1"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1191)

<a id="rule-452fcb5b6c132"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3t_tensor_op_gmma_f32 / 64x128x128_tma_epilogue`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1227)

<a id="rule-35575b2183f40"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32 / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L93)

<a id="rule-d7a61953db829"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32 / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L128)

<a id="rule-67e9b9e6ec135"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32 / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L93)

<a id="rule-a8741ef0aa96d"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32 / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L128)

<a id="rule-7690e98ca296e"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L93)

<a id="rule-8175f1358ad40"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L128)

<a id="rule-89cbb2eacdc71"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L163)

<a id="rule-efc838f0659eb"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L93)

<a id="rule-cf986399ce88c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L128)

<a id="rule-6d5c904b8cce5"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L163)

<a id="rule-e8e77e622d317"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L93)

<a id="rule-5d37aed323bb2"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L128)

<a id="rule-82066cc68750d"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L163)

<a id="rule-b7f127bdfef5f"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L93)

<a id="rule-e5838cd520081"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L128)

<a id="rule-0e62e266e55b2"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L163)

<a id="rule-6d3172092e6a9"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L93)

<a id="rule-9bd8c3bc2a811"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L128)

<a id="rule-e05eccb782f77"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L163)

<a id="rule-f4628b0697747"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L93)

<a id="rule-ff1341af3192a"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L128)

<a id="rule-2f4329996687c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L163)

<a id="rule-df08578a78d3e"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 64x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L92)

<a id="rule-b1943d1b9da74"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 64x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L129)

<a id="rule-bb1bb287b6604"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L164)

<a id="rule-d7acaeeb63c28"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L199)

<a id="rule-0cc868db354eb"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128_2x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L234)

<a id="rule-de2bd032f03f8"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L269)

<a id="rule-c1ddcc3525671"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_pingpong_epilogue / 64x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L305)

<a id="rule-7c870e450d531"></a> `SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_pingpong_epilogue / 64x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L341)

<a id="rule-d58dd0e766e94"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_cooperative_epilogue / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L377)

<a id="rule-4e5d1a4ac89f4"></a> `SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_cooperative_epilogue / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L413)

<a id="rule-29c3fb774ccd1"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 64x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L92)

<a id="rule-49846166cd826"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 64x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L129)

<a id="rule-632602fe51042"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L164)

<a id="rule-536c3f93b8bee"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128_1x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L199)

<a id="rule-a72a1b61c7eb4"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128_2x1x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L234)

<a id="rule-26551cdaa5111"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 128x128x128_2x2x1`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L269)

<a id="rule-1b910daf2ab0e"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_pingpong_epilogue / 64x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L305)

<a id="rule-1805972dfbe8e"></a> `SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_pingpong_epilogue / 64x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L341)

<a id="rule-ff578e7b44416"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_cooperative_epilogue / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L377)

<a id="rule-b8c37de5f1f79"></a> `SM90_Device_Gemm_s8t_s8n_s8t_tensor_op_gmma_s32_cooperative_epilogue / 128x128x128`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L413)

<a id="rule-d529a2a688f4b"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32 / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L92)

<a id="rule-beaf7917eda07"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32 / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L127)

<a id="rule-ea5d5acb4f760"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32 / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L92)

<a id="rule-abb0b064775a4"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32 / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L127)

<a id="rule-fe531aa097a57"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L92)

<a id="rule-f1ad28e2cd5ee"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L127)

<a id="rule-0884ec1a17cf3"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L162)

<a id="rule-09bb96b786850"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L92)

<a id="rule-b88ad4d272bf7"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L127)

<a id="rule-c188a304dc3c8"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L162)

<a id="rule-38af95340b9c4"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L92)

<a id="rule-182de110a0447"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L127)

<a id="rule-e8d9e7db22b8b"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L162)

<a id="rule-57a09aca49aa5"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L92)

<a id="rule-6749ca6868004"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L127)

<a id="rule-399796815273d"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L162)

<a id="rule-6046356aaa7a8"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L92)

<a id="rule-855d33acee866"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L127)

<a id="rule-d8795394450f9"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L162)

<a id="rule-e25d3a3a89a43"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L92)

<a id="rule-df72276301be1"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L127)

<a id="rule-9baeeb5b19270"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align1_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L162)

<a id="rule-4fa3eda92f46a"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L90)

<a id="rule-0583be6340a04"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L127)

<a id="rule-c1328856100b2"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L164)

<a id="rule-c04d26a572147"></a> `SM90_Device_Gemm_tf32t_tf32t_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L201)

<a id="rule-15b70486eeb0c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L90)

<a id="rule-25c12b98b4739"></a> `SM90_Device_Gemm_tf32n_tf32n_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L127)

<a id="rule-bc0dc00c30fdb"></a> `SM90_Device_Gemm_tf32n_tf32t_f32n_tensor_op_gmma_f32 / 64x128x32`。测试驱动 `test::gemm::device::TestAll<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L164)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
