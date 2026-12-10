# SM100 · 内核配置如何取值（38）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0d4f3c4585335"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L118)

<a id="rule-844b7be6cb7e0"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L118)

<a id="rule-83f95bacf0f45"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L104)

<a id="rule-1e0c4b9ed7c7b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L105)

<a id="rule-016839e5cd3dc"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L104)

<a id="rule-8f66f861717bc"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L104)

<a id="rule-2821f803c2458"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L104)

<a id="rule-df8a46406ab48"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L104)

<a id="rule-922e8e2fb704c"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-88ec6292e67c9"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-62c3a614c473d"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-fb0a2c4985881"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-99cbe3f169ae9"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-0b6f52490d82d"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-919f0eeecfb99"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-753f5a5da3260"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L101)

<a id="rule-e4007594e3e3f"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-b53e0c47024b8"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-3c33dd30201e3"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-814fccd57231b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-bf05a44c793ab"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L101)

<a id="rule-f8d61f9b843f8"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L102)

<a id="rule-557ba0b34ebac"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L101)

<a id="rule-619a6d0505979"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L101)

<a id="rule-e12d23a9adc6a"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L101)

<a id="rule-3db077f804442"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L101)

<a id="rule-839ddcba68f23"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1169)

<a id="rule-4fcce5c55a4e6"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1170)

<a id="rule-59159b6b3c43f"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1169)

<a id="rule-72f094f3306fb"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1169)

<a id="rule-a9ab5f2532694"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1169)

<a id="rule-c28911a428bca"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1169)

<a id="rule-6852a8d050b8e"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1047)

<a id="rule-c8d6cfc352eef"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1048)

<a id="rule-f668fe1195889"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1047)

<a id="rule-c5882cd584ca6"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1047)

<a id="rule-27b80c56fadce"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1047)

<a id="rule-b8119a8140fec"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1047)

<a id="rule-8a094c0e47e60"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L421)

<a id="rule-5fc91172dfe8c"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L422)

<a id="rule-cb8a31f37aee4"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L421)

<a id="rule-27333a09466be"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L421)

<a id="rule-75f16ab87af54"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L421)

<a id="rule-50c5db63e3346"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L421)

<a id="rule-c10999bd23cba"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L76)

<a id="rule-b0e18ffb7ff9f"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L75)

<a id="rule-a20d7f5590a90"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L75)

<a id="rule-6efe0db5e9834"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L75)

<a id="rule-4f36f3200a8f9"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L75)

<a id="rule-a05dedf79aae2"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L73)

<a id="rule-67d38d62542e8"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L63)

<a id="rule-74de18c7fac02"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L77)

<a id="rule-ad83055e25f85"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L76)

<a id="rule-d607cdf354bba"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L76)

<a id="rule-3c5b41a9e4097"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L76)

<a id="rule-acf5534ce86e8"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L76)

<a id="rule-b96a9cccac96c"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L74)

<a id="rule-2141726543c46"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L64)

<a id="rule-250861b6e7d9d"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L78)

<a id="rule-703e5bd116839"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L77)

<a id="rule-9813fcca5ab33"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L77)

<a id="rule-471554e944b1c"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L77)

<a id="rule-69b340db2af3a"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L77)

<a id="rule-aaacbcad6cc28"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L75)

<a id="rule-231f210ee0223"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L65)

<a id="rule-aa3b19c7425f8"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L75)

<a id="rule-3d75a267d438f"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L74)

<a id="rule-7295613be0c7b"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L74)

<a id="rule-8e9750eada163"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L74)

<a id="rule-8611d52cf6a0a"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L74)

<a id="rule-72ce866bc5283"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L72)

<a id="rule-d8e1bd80f3aea"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L62)

<a id="rule-3fd7c8cb05f93"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L86)

<a id="rule-f5eef12f8f676"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L85)

<a id="rule-0acdae8403f67"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L85)

<a id="rule-84e7fe70e1b8c"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L85)

<a id="rule-968d92986e645"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L85)

<a id="rule-4de5c5c82d0fd"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L83)

<a id="rule-4735723ef0dc2"></a> `Sm100FmhaCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L73)

<a id="rule-72f1c21e74a71"></a> `Sm100FmhaFwdEpilogueTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L61)

<a id="rule-735c39fecd09d"></a> `Sm100FmhaFwdEpilogueTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L61)

<a id="rule-425aec9933ef9"></a> `Sm100FmhaFwdEpilogueTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L62)

<a id="rule-79a64c0c0935d"></a> `Sm100FmhaFwdEpilogueTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_epilogue_tma_warpspecialized.hpp#L62)

<a id="rule-bd02de741888f"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L148)

<a id="rule-d9e5e922c6ba9"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L147)

<a id="rule-beff914623b62"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L147)

<a id="rule-0d152ee7423e7"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L147)

<a id="rule-0a3cc72fd2ae5"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L147)

<a id="rule-9ad8ab128554e"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L106)

<a id="rule-fb49fb4fb9fb6"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L89)

<a id="rule-041acab0a922f"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L149)

<a id="rule-26223eb67da73"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L148)

<a id="rule-9236bd57393b9"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L148)

<a id="rule-9aa5f470deb55"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L148)

<a id="rule-95f6834e2a8fb"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L148)

<a id="rule-125c8eaf90c18"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L107)

<a id="rule-7665efc1d8a8c"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L90)

<a id="rule-bdd03ec711d76"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L150)

<a id="rule-b65fbe68b3d84"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L149)

<a id="rule-ce460d4019cb9"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L149)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
