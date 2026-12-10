# 架构 sm103 · 编译与分发条件（4）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-b020a7bef18a7"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1019)

<a id="target-e0740e1429962"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/dispatch_policy.hpp#L1388)

<a id="target-769608081f47e"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/dispatch_policy.hpp#L1399)

<a id="target-529a27aa5ca41"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/dispatch_policy.hpp#L1410)

<a id="target-3205cb919e8ce"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/dispatch_policy.hpp#L1421)

<a id="target-4d2e556586881"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1252)

<a id="target-952828f8f5f24"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1263)

<a id="target-ca981a5ff2601"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1274)

<a id="target-a29a0ec925f9d"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L1285)

<a id="target-85361737dbb1a"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1408)

<a id="target-b506c52762b51"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1420)

<a id="target-e9af4e48cda5e"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1431)

<a id="target-c894986383d8d"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L1443)

<a id="target-00a009f9eb913"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1281)

<a id="target-1df982aa21c36"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1292)

<a id="target-af8a67651eb91"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1303)

<a id="target-3ef5c4cc86a78"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L1314)

<a id="target-6bf2ad140bec2"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1410)

<a id="target-27281612871fd"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1422)

<a id="target-280ef2ee57421"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1433)

<a id="target-36134aefa630a"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L1445)

<a id="target-cfae02d92cbf8"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1281)

<a id="target-9726696b899f7"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1292)

<a id="target-509ca9ebc4360"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1303)

<a id="target-b8e5f727792de"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L1314)

<a id="target-22ff4a04d7ce6"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L73)

<a id="target-f1254e019c3ec"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L73)

<a id="target-cfe9bdc945a83"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L73)

<a id="target-396148e9d652b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L73)

<a id="target-866d250c1c1f3"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L73)

<a id="target-dbd09c5e8d748"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L73)

<a id="target-6a7478a1f4fa5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L73)

<a id="target-9600d3dd9c1a7"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L73)

<a id="target-1f76b071d96e5"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L73)

<a id="target-54b06acac8a06"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L73)

<a id="target-c34211d0d917d"></a> 该版在 `Sm103` 的选择器/实例表中出现 `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L115)

<a id="target-65c574f33050e"></a> 该版在 `sm103` 的选择器/实例表中出现 `_1SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L124)

<a id="target-8bc6659e7a3e3"></a> 该版在 `sm103` 的选择器/实例表中出现 `_2SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L130)

<a id="target-f2a49a0cc8ff7"></a> 该版在 `sm103` 的选择器/实例表中出现 `_1SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L136)

<a id="target-f701013bd355c"></a> 该版在 `sm103` 的选择器/实例表中出现 `_2SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L142)

<a id="target-7f38a31340fca"></a> 该版在 `sm103` 的选择器/实例表中出现 `_1SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L148)

<a id="target-56cd4142813d9"></a> 该版在 `sm103` 的选择器/实例表中出现 `_2SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L154)

<a id="target-c157b6b435a29"></a> 该版在 `sm103` 的选择器/实例表中出现 `_2SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L160)

<a id="target-f37387d32e419"></a> 该版在 `sm103` 的选择器/实例表中出现 `_2SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L166)

<a id="target-ea09122d3b017"></a> 该版在 `sm103` 的选择器/实例表中出现 `_2SM_sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L172)

<a id="target-098c311062b3b"></a> 该版在 `Sm103` 的选择器/实例表中出现 `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L221)

<a id="target-84af34a41117f"></a> 该版在 `Sm103` 的选择器/实例表中出现 `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L227)

<a id="target-78b81e81dcb07"></a> 该版在 `Sm103` 的选择器/实例表中出现 `dispatchNVFP4xNVFP4GemmClusterShapeSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_cutlass_template_sm103.h#L233)

<a id="target-93084d6fd2cf9"></a> 预处理判断 `#ifndef FLASHINFER_FP4_GEMM_TEMPLATE_SM103_H_` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L16)

<a id="target-e28a1d55a9f21"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L60)

<a id="target-1d1f3e475d24a"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L69)

<a id="target-1b525581ece1f"></a> 此处分支对 `SM_103` 使用 `if ((sm1 == kSM_100f && (sm2 == kSM_100 &#124;&#124; sm2 == kSM_103)) &#124;&#124;` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L60)

<a id="target-3781493857d14"></a> 此处分支对 `SM_103` 使用 `if (gpuSM == kSM_103)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L68)

<a id="target-958482528b4f8"></a> 此处分支对 `SM_103` 使用 `return kernelSM == kSM_100f &#124;&#124; kernelSM == kSM_103;` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L69)

<a id="target-bfed24b493a53"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L52)

<a id="target-eca1b2a1673ba"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L58)

<a id="target-73835e5390738"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L69)

<a id="target-2c893467652b2"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L70)

<a id="target-58e1de9a4a76c"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L95)

<a id="target-3c9ae8966a7de"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L111)

<a id="target-216080053e208"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L376)

<a id="target-393b35f7dc83a"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L379)

<a id="target-968fcdaf04b2c"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L387)

<a id="target-56256ca0dfd56"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L389)

<a id="target-e7ff5245c1bbd"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L390)

<a id="target-b8860984c7bc8"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L491)

<a id="target-23e31035453ce"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L492)

<a id="target-37794fc3f597e"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L493)

<a id="target-cacba62eb4d6e"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_traits.h#L494)

<a id="target-59f826212bbe6"></a> 条件 `#      elif defined(__CUDA_ARCH_FEAT_SM103_ALL)` 的编译分支启用 _LIBCUDA_PTX_ARCH_SPECIFIC。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/ptx_helper_functions.h#L48)

<a id="target-0f357db3903b8"></a> 条件 `#  ifndef NV_PROVIDES_SM_103` 的编译分支启用 _NV_TARGET_VAL_SM_103, NV_PROVIDES_SM_103, NV_IS_EXACTLY_SM_103。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L186)

<a id="target-d7c49c11b8f76"></a> 条件 `#    if (__CUDA_ARCH__ == _NV_TARGET_VAL_SM_103)` 的编译分支启用 _NV_TARGET_BOOL___NV_IS_EXACTLY_SM_103, _NV_TARGET___NV_IS_EXACTLY_SM_103。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L190)

<a id="target-5b50bfdf1dc77"></a> 条件 `#    if (__CUDA_ARCH__ >= _NV_TARGET_VAL_SM_103)` 的编译分支启用 _NV_TARGET___NV_PROVIDES_SM_103, _NV_TARGET_BOOL___NV_PROVIDES_SM_103。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L197)

<a id="target-a033e4dfb4422"></a> 实例化受 `NV_PROVIDES_SM_103` 约束，目标标签为 `SM_103`。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L204)

<a id="target-6a771b590dc31"></a> 条件 `#  ifndef NV_HAS_FEATURE_SM_103a` 的编译分支启用 NV_HAS_FEATURE_SM_103a。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L207)

<a id="target-3345fe5debcf4"></a> 条件 `#    if defined(__CUDA_ARCH_FEAT_SM103_ALL) &#124;&#124; (defined(__CUDA_ARCH_SPECIFIC__) && (__CUDA_ARCH_SPECIFIC__ == 1030))` 的编译分支启用 _NV_TARGET_BOOL___NV_HAS_FEATURE_SM_103a。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L209)

<a id="target-a5d7ad514daf1"></a> 实例化受 `NV_HAS_FEATURE_SM_103a` 约束，目标标签为 `SM_103a`。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L214)

<a id="target-e2ff2a5309c8c"></a> 条件 `#  ifndef NV_HAS_FEATURE_SM_103f` 的编译分支启用 NV_HAS_FEATURE_SM_103f。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L323)

<a id="target-7d48bcb2ff0da"></a> 实例化受 `NV_HAS_FEATURE_SM_103f` 约束，目标标签为 `SM_103f`。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__cccl/ptx_isa.h#L330)

<a id="target-27d1a549248e1"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/all_arch_ids.pass.cpp#L38)

<a id="target-180a91d10da82"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/all_arch_ids.pass.cpp#L44)

<a id="target-0630c59ed0dea"></a> 此库把目标名 `SM_103a` 与本地架构枚举/数值 `SM_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L39)

<a id="target-98dd09ad93bc6"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L40)

<a id="target-559b3e98b296c"></a> 此库把目标名 `SM_103` 与本地架构枚举/数值 `SM_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L74)

<a id="target-31db56772f211"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L75)

<a id="target-197845ba735f8"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L104)

<a id="target-0346c6e4412cb"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L110)

<a id="target-d2f5e0eceec42"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L35)

<a id="target-c3c0fb0f05047"></a> 此库把目标名 `sm_103a` 与本地架构枚举/数值 `sm_103a` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L41)

<a id="target-1a56d139cbc14"></a> 此库把目标名 `sm_103` 与本地架构枚举/数值 `sm_103` 关联。该映射只用于代码选择。 [具体源行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_traits.c2h.cu#L65)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
