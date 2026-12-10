# 架构 sm103 · 编译与分发条件（13）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-0cc7789941e5f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L123)

<a id="target-db141f9e30355"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L59)

<a id="target-4a77df07309ba"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L66)

<a id="target-699b3978cc61a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L77)

<a id="target-d61b98edf72a6"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L84)

<a id="target-7e7086e1f50e9"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L105)

<a id="target-b03a229e16bd0"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L116)

<a id="target-7d25731b9e377"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L123)

<a id="target-15d4d3c373dde"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L59)

<a id="target-d1286b5fcb1bf"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L66)

<a id="target-54771529b9661"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L77)

<a id="target-52965e84577dc"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L84)

<a id="target-ee6b0d305eebd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L105)

<a id="target-32817bcb723bd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L116)

<a id="target-3e3d23148096b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L123)

<a id="target-8b2de8f26c151"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L59)

<a id="target-d8f46c2e3c692"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L63)

<a id="target-bf6d365e1cabc"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L74)

<a id="target-16e806d73a842"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L81)

<a id="target-962218af39917"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L100)

<a id="target-741d98fdd5e93"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L111)

<a id="target-1e360886c04ca"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L118)

<a id="target-7dc6b3bf546d8"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L138)

<a id="target-ab8909a08d50f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L150)

<a id="target-b38aeed0913af"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L157)

<a id="target-5241c2ec4444a"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L59)

<a id="target-cd63c3e743c15"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L63)

<a id="target-6e283f9cf6a4b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L74)

<a id="target-b6ed58a564e04"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L81)

<a id="target-dce2f6743980c"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L100)

<a id="target-19db824c4d7da"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L111)

<a id="target-1457986ce40ab"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L118)

<a id="target-400e71c55cbb7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L138)

<a id="target-069dd5a485899"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L150)

<a id="target-49a4233343a0e"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L157)

<a id="target-cfb256ea59c73"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L59)

<a id="target-d3be201c73a62"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L63)

<a id="target-c899584172258"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L74)

<a id="target-48dd16caa0dfd"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L81)

<a id="target-19629e233613e"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L59)

<a id="target-d43b9be5b5dba"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L63)

<a id="target-01f6205714b62"></a> 该版在 `Sm103` 的选择器/实例表中出现 `OpClassBlockScaledTensorOp`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L74)

<a id="target-246963b93f644"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L81)

<a id="target-228c13037b972"></a> 此库把目标名 `Sm103` 与本地架构枚举/数值 `Sm103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/arch_mappings.h#L137)

<a id="target-40711ae4cb89b"></a> 此库把目标名 `Sm103` 与本地架构枚举/数值 `Sm103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/arch_mappings.h#L141)

<a id="target-5fdf695ca1356"></a> 此库把目标名 `Sm103` 与本地架构枚举/数值 `Sm103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/arch_mappings.h#L137)

<a id="target-b8f9200cf8c2e"></a> 此库把目标名 `Sm103` 与本地架构枚举/数值 `Sm103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/arch_mappings.h#L141)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
