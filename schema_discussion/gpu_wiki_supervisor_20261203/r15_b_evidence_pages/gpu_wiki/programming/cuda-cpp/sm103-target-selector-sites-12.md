# 架构 sm103 · 编译与分发条件（12）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-b66b1e9bdc08e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L162)

<a id="target-124a754c4ecbd"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L59)

<a id="target-d2c508dac8176"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L66)

<a id="target-edab146114fe3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L77)

<a id="target-8c818ec39aa17"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L84)

<a id="target-c11bb2e5a28bc"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L105)

<a id="target-d4f65495dc928"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L116)

<a id="target-32c3cb6dc9dea"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L123)

<a id="target-b47d85a614ef5"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L59)

<a id="target-bb0a10cd3055b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L66)

<a id="target-56e8ec7abff11"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L77)

<a id="target-d68462d6bde54"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L84)

<a id="target-db7a0b1d67cf5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L105)

<a id="target-d658b4e385bb9"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L116)

<a id="target-d581ac5ba29b4"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L123)

<a id="target-c9e34d90186f4"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L59)

<a id="target-4b05edf94e6c7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L66)

<a id="target-6f301e5cebebe"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L77)

<a id="target-2fa6c4d2544ec"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L84)

<a id="target-6ef6207c1ca90"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L105)

<a id="target-f9d155ad6177e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L116)

<a id="target-09590893bbde2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L123)

<a id="target-fa2a3c4774b7c"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L59)

<a id="target-02d280968fcc8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L66)

<a id="target-2c2760bbae1d4"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L77)

<a id="target-1e233cd3ca777"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L84)

<a id="target-d56778cafc59b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L105)

<a id="target-007bc8a4c902d"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L116)

<a id="target-c8e4a27629baf"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L123)

<a id="target-8c27dc2f7f391"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L59)

<a id="target-c75f260bf0139"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L66)

<a id="target-5288ae0428239"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L77)

<a id="target-5ff268cee75ee"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L84)

<a id="target-38098e69fd423"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L105)

<a id="target-f203cbf7de896"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L116)

<a id="target-b5139e18b9e98"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L123)

<a id="target-bee4165f7dcbc"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L59)

<a id="target-e9d8b6ba7266e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L66)

<a id="target-db3c3e961f430"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L77)

<a id="target-fbfe50b66971a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L84)

<a id="target-f0343d7ffff10"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L105)

<a id="target-38cfcc1517b1a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L116)

<a id="target-a9f4d164afc95"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L123)

<a id="target-9160955ce4d7d"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L59)

<a id="target-5570ba950ef3d"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L66)

<a id="target-fe969512e1113"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L77)

<a id="target-8cff58439f713"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L84)

<a id="target-5773a71b6cdec"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L105)

<a id="target-af07a3446705d"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L116)

<a id="target-c8d9667344ee4"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L123)

<a id="target-36dfe5f87092b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L144)

<a id="target-dc30044dd4183"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L155)

<a id="target-7513278d4b752"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L162)

<a id="target-6293d07beef78"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L59)

<a id="target-e0246945bdc0a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L66)

<a id="target-5aa0a88d594a9"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L77)

<a id="target-3a2df10892d6c"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L84)

<a id="target-5b3d0a293b5ca"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L105)

<a id="target-58cf73ef94c13"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L116)

<a id="target-387020fc3e346"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L123)

<a id="target-9ef9ee6ab9e93"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L144)

<a id="target-636bbcde2a9a2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L155)

<a id="target-c88234d7fbaf1"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L162)

<a id="target-c3e21769acea6"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L59)

<a id="target-08ce446db4eca"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L66)

<a id="target-39455863af976"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L77)

<a id="target-ef90fe2ebbab8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L84)

<a id="target-2bfe128b658ff"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L105)

<a id="target-fb19a354ada27"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L116)

<a id="target-7bacfc8cfe2f8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L123)

<a id="target-c623f64530bc4"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L59)

<a id="target-ab9a61a4a3633"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L66)

<a id="target-ddc186817902e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L77)

<a id="target-6b61db2933987"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L84)

<a id="target-d3ad650668dc5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L105)

<a id="target-63852e7a3bb2f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L116)

<a id="target-2781d2058ddc3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L123)

<a id="target-edd695e6bcf80"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L59)

<a id="target-b3ca88b1fd2d2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L66)

<a id="target-c9d94519178aa"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L77)

<a id="target-4d3dce66f1501"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L84)

<a id="target-ff0710cdcc4a6"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L105)

<a id="target-48c9e6df49b81"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L116)

<a id="target-b4f05693da9ac"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L123)

<a id="target-3186a99ae0d77"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L59)

<a id="target-71fee6d8df8a8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L66)

<a id="target-a6a142f5bd969"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L77)

<a id="target-39714c5cf1f9e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L84)

<a id="target-7051c4b963a45"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L105)

<a id="target-5f5964063419e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L116)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
