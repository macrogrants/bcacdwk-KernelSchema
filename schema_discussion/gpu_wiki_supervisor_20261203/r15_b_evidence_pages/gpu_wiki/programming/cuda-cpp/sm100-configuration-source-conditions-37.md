# SM100 · 内核配置如何取值（37）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9991835b1ae28"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L103)

<a id="rule-831556eb6f96a"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L104)

<a id="rule-bb24bd308e5d4"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L103)

<a id="rule-2996cf74cc873"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L103)

<a id="rule-eb8e5bddc3bd8"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L103)

<a id="rule-25d15d5658f6c"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。MMA 组织 `kMma` 取 `kWarpgroup2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L103)

<a id="rule-f4d69b7b77b81"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L98)

<a id="rule-a9901947c1245"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-0ca96498b13e0"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L98)

<a id="rule-09644322e5532"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L98)

<a id="rule-eb8d0af5ab20b"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L98)

<a id="rule-3406570fc1124"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup0` 取 `160-8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L98)

<a id="rule-6cb62730a8c69"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-ad382000a63f0"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-b6d5405b83bf9"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-5b6cfcee44371"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-00b90cebaebe0"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-cb959059e0cd3"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup1` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L99)

<a id="rule-2e138546016d2"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-f816adceda8af"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L101)

<a id="rule-a226e050a4300"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-1fe92521d1a32"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-79ae3d2c25af0"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-663100c816d07"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`。参与组或分组 `kWarpgroup2` 取 `96`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L100)

<a id="rule-5052ffd2d9f11"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1170)

<a id="rule-4f07bf13521f8"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1171)

<a id="rule-a205afaee6e59"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1184)

<a id="rule-16abf1055e414"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1184)

<a id="rule-e178fafdde2cf"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1184)

<a id="rule-647e073320f94"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::compute`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1184)

<a id="rule-fab00e268e485"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1041)

<a id="rule-96869e764b35e"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1042)

<a id="rule-7b8caae8713eb"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1053)

<a id="rule-a5bdb1a33f2a4"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1053)

<a id="rule-16c017e81785b"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1053)

<a id="rule-cc5c08e2ec609"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::epilogue`。参与组或分组 `kNumWarpgroups` 取 `kNumComputeWarps / 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1053)

<a id="rule-9aa9df5dfecf3"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L414)

<a id="rule-672fe907eaf57"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L415)

<a id="rule-de8160a7fb988"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L418)

<a id="rule-3f9bc4a27cdb9"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L418)

<a id="rule-a76887e7e273d"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L418)

<a id="rule-357eda3ad9e1e"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized::quantize`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L418)

<a id="rule-57447784c410f"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L89)

<a id="rule-c4754f48cb854"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L90)

<a id="rule-9f46d7129f799"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L89)

<a id="rule-61d9f70abbbdd"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L89)

<a id="rule-5efeb8fe87ea0"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L89)

<a id="rule-c52faf3f3d54c"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L89)

<a id="rule-34fefff4997f3"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L90)

<a id="rule-ad20498410e3c"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L91)

<a id="rule-8719309e7821d"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L90)

<a id="rule-1dbf843d5da44"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L90)

<a id="rule-e4a491641bd60"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L90)

<a id="rule-44638abd08f83"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L90)

<a id="rule-be66d5128875c"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-b2778ef1673c2"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L118)

<a id="rule-76826e8dea170"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-4ab9c52050004"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-18e7a3e8d3f39"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-f834ca406fdb0"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-b18f1483cb381"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-a4cef55abd511"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-cf8b823e88e69"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-a7e1df803dd35"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-a90857019283c"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-b88755d7ac15b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-e6a8332427f78"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-41adcb9ac03f6"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L121)

<a id="rule-ea990aa216b51"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-faf59e2e3adb0"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-2d66ba7e41349"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-5962705acd66b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-8375bce822559"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L190)

<a id="rule-db7f58ab7eecf"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L191)

<a id="rule-89d5af07ed07e"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L190)

<a id="rule-6a12cc37ba8b2"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L190)

<a id="rule-a27cf733b26f9"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L190)

<a id="rule-da887547bc711"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L190)

<a id="rule-793e7219ebbab"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L201)

<a id="rule-28df420d0dc38"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L202)

<a id="rule-8c9958064d79b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L201)

<a id="rule-1a52bbd1fee78"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L201)

<a id="rule-ce1a15ca15f13"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L201)

<a id="rule-202c5a093e5be"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L201)

<a id="rule-ee05efd5b1f48"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L121)

<a id="rule-97d83cf5c056d"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L122)

<a id="rule-ccb81002c62ad"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L121)

<a id="rule-0a4ef6a2ef5cf"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L121)

<a id="rule-deead3558c0fd"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L121)

<a id="rule-bcf610a662a89"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L121)

<a id="rule-8d7852cdbc99b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程布局 `kLoadPerThread` 取 `TileShapeQ{} / NumThreadsPerWarp`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-305af046a5297"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程布局 `kLoadPerThread` 取 `TileShapeQ{} / NumThreadsPerWarp`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L93)

<a id="rule-b476fdee3713b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程布局 `kLoadPerThread` 取 `TileShapeQ{} / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-bc206488ab251"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程布局 `kLoadPerThread` 取 `TileShapeQ{} / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-4c68633ece341"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程布局 `kLoadPerThread` 取 `TileShapeQ{} / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-8556b8a9bc010"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程布局 `kLoadPerThread` 取 `TileShapeQ{} / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-1c742d5247a0b"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L118)

<a id="rule-70638eedef958"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L119)

<a id="rule-6811b62646c2d"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L118)

<a id="rule-62c195672a3b6"></a> `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L118)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
