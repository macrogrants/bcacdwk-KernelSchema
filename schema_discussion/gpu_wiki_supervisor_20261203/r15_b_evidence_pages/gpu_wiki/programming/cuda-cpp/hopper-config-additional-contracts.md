# HOPPER · 配置与计算方式

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-f9cc0b603614639"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `2`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L74)

<a id="contract-61c4f5a19a30e3b"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `2`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_sum_OdO.hpp#L74)

<a id="contract-1945474ee040e90"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `4`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L80)

<a id="contract-e7db2dbb546ba46"></a> `Arguments`。配置 `kElementsPerLoad` 在本体取 `4`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_bwd_convert.hpp#L80)

<a id="contract-dc82bec1e5a25ad"></a> `FmhaKernelTmaWarpSpecialized`。配置 `kIsEpilogueLocked` 在本体取 `find_option_t<Tag::kIsEpilogueLocked, false_type, Options...>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L54)

<a id="contract-32c9106f9072dff"></a> `FmhaKernelTmaWarpSpecialized`。配置 `kIsEpilogueLocked` 在本体取 `find_option_t<Tag::kIsEpilogueLocked, false_type, Options...>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L54)

<a id="contract-bb09b6f418e818c"></a> `FmhaKernelTmaWarpSpecialized`。配置 `kIsEpilogueLocked` 在本体取 `find_option_t<Tag::kIsEpilogueLocked, false_type, Options...>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L54)

<a id="contract-750d86998e7c8ec"></a> `FmhaMainloopTmaWarpSpecialized`。配置 `NumMmaWarpGroups` 在本体取 `find_option_t<Tag::kNumMmaWarpGroups, Int<2>, Options...>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L73)

<a id="contract-f19f44eb1a8ee16"></a> `FmhaMainloopTmaWarpSpecialized`。配置 `NumMmaWarpGroups` 在本体取 `find_option_t<Tag::kNumMmaWarpGroups, Int<2>, Options...>::value`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L73)

[返回HOPPER 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
