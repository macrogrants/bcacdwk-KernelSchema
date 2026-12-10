# 架构 sm103 · 编译与分发条件（11）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-7174a786e8ec7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L119)

<a id="target-69a132720959a"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L59)

<a id="target-0df1c88a07564"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L63)

<a id="target-1632224df5e71"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L74)

<a id="target-ab9057fdb78c4"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L81)

<a id="target-f4efc9f2b2683"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L99)

<a id="target-88a7ab36cdfd8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L110)

<a id="target-15f9648b5ea15"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L117)

<a id="target-36441c7d85942"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L59)

<a id="target-1f952c49165f7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L63)

<a id="target-1ec9cedeffbdb"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L74)

<a id="target-925772298024d"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L81)

<a id="target-dcbead511cf0f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L99)

<a id="target-4554002f7bf40"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L110)

<a id="target-9be20a7c7ab98"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L117)

<a id="target-8becc2ac2e35b"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L59)

<a id="target-cda1f592946ce"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L63)

<a id="target-2e683e18e6e3f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L74)

<a id="target-ae44bd8539fe9"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L81)

<a id="target-3bf5838db5887"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L99)

<a id="target-da48bc584bfbc"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L110)

<a id="target-d7661340c1750"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L117)

<a id="target-59645dc76c84f"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L59)

<a id="target-3b7453f2547f3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L63)

<a id="target-137ba26d3f41b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L74)

<a id="target-e3b58b8ffffe0"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L81)

<a id="target-1cec055546f38"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L99)

<a id="target-6fb0243ac1596"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L110)

<a id="target-891b29f48c9f3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L117)

<a id="target-4fab99cb5822c"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L59)

<a id="target-c3f7be906f8b5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L63)

<a id="target-472d2e98c8e88"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L75)

<a id="target-381ce75e88343"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L82)

<a id="target-715f18c237fa6"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L101)

<a id="target-f8cd297cc206f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L113)

<a id="target-58be20452bf0b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L120)

<a id="target-d86c0fc71b73c"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L59)

<a id="target-6c578a1ac24f2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L63)

<a id="target-79ba8edebc63b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L75)

<a id="target-6666410997e9f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L82)

<a id="target-116cc56e0adcb"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L101)

<a id="target-4701099b5e427"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L113)

<a id="target-6b10840fff898"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L120)

<a id="target-9a7740f17f464"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L59)

<a id="target-60c2c1604b515"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L63)

<a id="target-d8fd2182239bc"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L75)

<a id="target-06931d0955ca2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L82)

<a id="target-ab0603118c2d1"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L100)

<a id="target-73baab4e7cf2e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L112)

<a id="target-462771e0dfdd6"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L119)

<a id="target-a20f636ae36b2"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L59)

<a id="target-cd3b2cc1b0d5a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L63)

<a id="target-fd2ab65cf7f66"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L75)

<a id="target-0198316d7bf6b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L82)

<a id="target-f39e2daf0de64"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L100)

<a id="target-796d006e6726e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L112)

<a id="target-b7f36470317ac"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L119)

<a id="target-a494c8d9924cf"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L59)

<a id="target-51bb010673325"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L63)

<a id="target-e14eca2c72abd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L74)

<a id="target-1300eeec8e130"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L81)

<a id="target-55272f665ab9f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L99)

<a id="target-0a38882c2a4fc"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L110)

<a id="target-be17c13962630"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L117)

<a id="target-fb6d3a1defd55"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L59)

<a id="target-138b4172691dd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L63)

<a id="target-ead0a5563c2f3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L74)

<a id="target-ae38c73c9a414"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L81)

<a id="target-f068a0c357d23"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L99)

<a id="target-912c6e2819d45"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L110)

<a id="target-e9a82d7039afd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L117)

<a id="target-543473e569172"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L59)

<a id="target-9c81c42760191"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L66)

<a id="target-60d0f337615cc"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L77)

<a id="target-8273a57718459"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L84)

<a id="target-8cfc99c00d9f6"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L105)

<a id="target-16846eea658e2"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L116)

<a id="target-b9d4e533765c0"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L123)

<a id="target-a3d7699f15fe3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L144)

<a id="target-20bff335f7442"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L155)

<a id="target-f062a4e916351"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L162)

<a id="target-3f343df27a752"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L59)

<a id="target-c4663977b9b20"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L66)

<a id="target-2121f3fcfb205"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L77)

<a id="target-10fbbd88d2619"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L84)

<a id="target-4098461dc6c4e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L105)

<a id="target-a0688229d7666"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L116)

<a id="target-89bcbe2532733"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L123)

<a id="target-341544bfd83cf"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L144)

<a id="target-b50c84d93820e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L155)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
