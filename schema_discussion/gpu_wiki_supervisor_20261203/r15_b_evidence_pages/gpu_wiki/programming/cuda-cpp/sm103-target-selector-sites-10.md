# 架构 sm103 · 编译与分发条件（10）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-15ed4b38bd6ea"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/CMakeLists.txt#L1137)

<a id="target-9331f55d0afa2"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_1sm_128x128` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/CMakeLists.txt#L1141)

<a id="target-ede071bd25469"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/CMakeLists.txt#L1147)

<a id="target-2fd45934b2c04"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_1sm_128x192` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/CMakeLists.txt#L1151)

<a id="target-26881f528073f"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/CMakeLists.txt#L1157)

<a id="target-81270ba6de1f9"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_1sm_128x256` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/CMakeLists.txt#L1161)

<a id="target-47c3206a7c759"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/CMakeLists.txt#L1167)

<a id="target-a2c1f40af0f96"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_1sm` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L993)

<a id="target-aef7bcfb83487"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L999)

<a id="target-b0af2977e5547"></a> 构建把 `cutlass_test_unit_gemm_device_f4_tensorop_sm103_nosmem` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1003)

<a id="target-1cd5a526806da"></a> 构建把 `sm103_gemm_f4_tensor_op_f32_nosmem.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1009)

<a id="target-0432a41dbcc4b"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_2sm` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1013)

<a id="target-a8f0360e32aca"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1019)

<a id="target-86b0ec701ab79"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_group_1sm_128x128` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1023)

<a id="target-11a26fd279018"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1029)

<a id="target-902d4da49b514"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_group_1sm_128x192` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1033)

<a id="target-ef5d576b4f8f8"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1039)

<a id="target-af8711ce687dd"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_group_2sm_256x192` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1043)

<a id="target-52652e2cf3f95"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1049)

<a id="target-8438ee08f5291"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_group_2sm_256x256` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1053)

<a id="target-875a741293684"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1059)

<a id="target-0ac296878155e"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_ptr_array_1sm_128x128` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1063)

<a id="target-8e1b8cb53be74"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1069)

<a id="target-b737e28edad6b"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_ptr_array_1sm_128x192` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1073)

<a id="target-a521314b03301"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1079)

<a id="target-64e4c04ee8d74"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_ptr_array_2sm_256x192` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1083)

<a id="target-c0ffd25103dcd"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1089)

<a id="target-057b21a116156"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_ptr_array_2sm_256x256` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1093)

<a id="target-67abbbcf03fc4"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1099)

<a id="target-d496306243467"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_streamk` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1103)

<a id="target-f323ad898a4a9"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1109)

<a id="target-caae15b2a6f6e"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_2sm_256x256` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1113)

<a id="target-d8195b5ace7a9"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1119)

<a id="target-4bbcb75744f76"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_2sm_256x192` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1123)

<a id="target-1efba1d5b7479"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1129)

<a id="target-c1f91dc75f4cb"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_2sm_256x128` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1133)

<a id="target-2b7c6d9beb1c0"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1139)

<a id="target-7702c02d8d681"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_1sm_128x128` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1143)

<a id="target-76973e1dc1e8d"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1149)

<a id="target-0ac7c52eb0e25"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_1sm_128x192` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1153)

<a id="target-8a6162e52b902"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1159)

<a id="target-e15d31c3401c9"></a> 构建把 `cutlass_test_unit_gemm_device_tensorop_sm103_1sm_128x256` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1163)

<a id="target-29077e334e6f9"></a> 构建把 `sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/CMakeLists.txt#L1169)

<a id="target-ad1a69a108502"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L59)

<a id="target-3b1e0a3cbf6a2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L63)

<a id="target-d9b3226380d75"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L74)

<a id="target-1c4eda0727e03"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L81)

<a id="target-d737a3d0c9266"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L99)

<a id="target-765afa2b3b734"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L110)

<a id="target-f958f5cb2e18f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L117)

<a id="target-f390d0e443716"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L136)

<a id="target-259d03f56897a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L147)

<a id="target-c7a4613333a57"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L154)

<a id="target-7a09e2048df85"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L59)

<a id="target-0f4312e2540b5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L63)

<a id="target-d6c66b09f9b6b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L74)

<a id="target-eaf1f1c91a2a8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L81)

<a id="target-caca384b01057"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L99)

<a id="target-2946d713a2fe1"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L110)

<a id="target-a17de900387b7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L117)

<a id="target-11d3576062e60"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L136)

<a id="target-f2d5dfea72b19"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L147)

<a id="target-a6ee309be771e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L154)

<a id="target-719931c520cf3"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L59)

<a id="target-472122b0a7bb0"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L63)

<a id="target-f8ac933e37908"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L74)

<a id="target-ff959467c256d"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L81)

<a id="target-b2738f9d5ccfa"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L100)

<a id="target-b0b796667b082"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L111)

<a id="target-ba6295ef9f559"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L118)

<a id="target-c41fdf1c0fb5c"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L59)

<a id="target-56fed518051f4"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L63)

<a id="target-dfd58bcdbbdc5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L74)

<a id="target-e55e3648afff7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L81)

<a id="target-1ba05a05a1199"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L100)

<a id="target-298f510bb5702"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L111)

<a id="target-2697ad26cb455"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L118)

<a id="target-8c7e12884ff91"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L59)

<a id="target-ebe5cbb0136c0"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L63)

<a id="target-f0c974fde82e1"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L75)

<a id="target-db21829eaeb9e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L82)

<a id="target-956bb4320af43"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L100)

<a id="target-743846c81ae42"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L112)

<a id="target-78c47910d1feb"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L119)

<a id="target-e8811ef4dcbe4"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L59)

<a id="target-5378a860a64d1"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L63)

<a id="target-8be94dc8de736"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L75)

<a id="target-5d5916f036140"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L82)

<a id="target-a591867c69a02"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L100)

<a id="target-7ed0887dc9ad3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L112)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
