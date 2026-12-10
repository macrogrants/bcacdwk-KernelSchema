# SM100 · 内核配置如何取值（39）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-63af56ad12ef9"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L149)

<a id="rule-f8ac22689aa8c"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L149)

<a id="rule-1288e91fdf80a"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L108)

<a id="rule-6b8e3d50af820"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L91)

<a id="rule-3761e42de71ff"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L147)

<a id="rule-6359328f5852b"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L146)

<a id="rule-dfea11b42f40b"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L146)

<a id="rule-ad147b4d47a8b"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L146)

<a id="rule-6c6dc1acfd860"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L146)

<a id="rule-47f64cb33576c"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L105)

<a id="rule-f144faa92c968"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L88)

<a id="rule-89be5674cf9af"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L160)

<a id="rule-3dacfab0ac682"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L159)

<a id="rule-1735447eb0527"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L159)

<a id="rule-5825f670a14ac"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L159)

<a id="rule-dff648d679c96"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L159)

<a id="rule-728d37b72873a"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-4b3c829683c01"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L98)

<a id="rule-43e6a90747132"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L219)

<a id="rule-c270e22553679"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L218)

<a id="rule-ba0445abdcb4c"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L218)

<a id="rule-1fac92b0e03c3"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L218)

<a id="rule-81eb22f0c1c37"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L218)

<a id="rule-0eb9d6656fdc4"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L156)

<a id="rule-7c3fbcf496259"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L144)

<a id="rule-6200c60574475"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L220)

<a id="rule-2a1c03b84e111"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L219)

<a id="rule-2e9dbbf6d7b07"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L219)

<a id="rule-40664800fa977"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L219)

<a id="rule-bce604ecf0be0"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L219)

<a id="rule-775ec21088c2c"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L157)

<a id="rule-bc82a31291f1b"></a> `Sm100FmhaFwdKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L145)

<a id="rule-c02083d5b4a6e"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L75)

<a id="rule-ff828e56b927b"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L84)

<a id="rule-69cf3a30408da"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L84)

<a id="rule-cd0799e6bf6fe"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L84)

<a id="rule-cd9c9a8099ebe"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L84)

<a id="rule-7676a644c9b7c"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L82)

<a id="rule-0547a5fc2f287"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-8d2e5c29cb6da"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `sizeof(Element_) == 1 ? 4 : 3`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-de6290a96ce23"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `sizeof(Element_) == 1 ? 4 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-51813cf170f48"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `sizeof(Element_) == 1 ? 4 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-d640ede36a51d"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `sizeof(Element_) == 1 ? 4 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-11dd46dc609aa"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `sizeof(Element_) == 1 ? 4 : 3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L75)

<a id="rule-726b8a020d06c"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L66)

<a id="rule-3ea7d45b6cb32"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L76)

<a id="rule-08fc53f542c32"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L76)

<a id="rule-36a466cddfe8c"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L76)

<a id="rule-95a2c6da545ac"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L76)

<a id="rule-49a6ec2049fd0"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L74)

<a id="rule-56f68863689a0"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L66)

<a id="rule-8e211cfebaef4"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L751)

<a id="rule-fe04d04aba117"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L793)

<a id="rule-ec68605076905"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L793)

<a id="rule-6a719c1f2509a"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L805)

<a id="rule-3f512d8bd6e1b"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L793)

<a id="rule-cc8ce0717bd7d"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L788)

<a id="rule-fcf0e4da48249"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L749)

<a id="rule-3b3f6faf24bd5"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/warp-specialization/full/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L836)

<a id="rule-43f7a8f8ceb99"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L878)

<a id="rule-5cf8b2ef05cac"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L878)

<a id="rule-98778eea96c14"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L890)

<a id="rule-7b0d2b0ddc129"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L878)

<a id="rule-7a0a96d1c556c"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L873)

<a id="rule-b657f624fdd20"></a> `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L834)

<a id="rule-85ef2ad1f02ff"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L102)

<a id="rule-399d766b546a9"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L102)

<a id="rule-64cc744d801db"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L102)

<a id="rule-b8c64f344faf2"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L102)

<a id="rule-4c9e8bf514e1b"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsCorrection` 取 `KernelSchedule::NumWarpsCorrection`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L102)

<a id="rule-133de5f2d39d8"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L103)

<a id="rule-45776e8e0e536"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L103)

<a id="rule-115610b11fe98"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L103)

<a id="rule-f294499b79b53"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L103)

<a id="rule-fee2e1781522f"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `KernelSchedule::NumWarpsEpilogue`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L103)

<a id="rule-1f64711cef38b"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L104)

<a id="rule-1dc85b896e7ee"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L104)

<a id="rule-606db56ba7ac0"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L104)

<a id="rule-2234deefeb8c9"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L104)

<a id="rule-40a200aeeb019"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsLoad` 取 `KernelSchedule::NumWarpsLoad`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L104)

<a id="rule-222b33f2e1bf0"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L101)

<a id="rule-a82047ded6435"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L101)

<a id="rule-fd8e2e255c333"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L101)

<a id="rule-1175b6f5ebaf5"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L101)

<a id="rule-3b7c4d8cde996"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarpsSoftmax` 取 `KernelSchedule::NumWarpsSoftmax`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L101)

<a id="rule-ac8b6a130798a"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L111)

<a id="rule-b63afd544d698"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L111)

<a id="rule-a47f96d980c12"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L111)

<a id="rule-4ef05f7987ebf"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L111)

<a id="rule-cdc4e6161569f"></a> `Sm100FmhaGenKernelWarpspecialized`。warp 数 `NumWarps` 取 `KernelSchedule::NumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L111)

<a id="rule-a2adfcd5e9310"></a> `Sm100FmhaGenKernelWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L183)

<a id="rule-9ec58ab4629c8"></a> `Sm100FmhaGenKernelWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L183)

<a id="rule-80ce599f2954c"></a> `Sm100FmhaGenKernelWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L183)

<a id="rule-5460076fe56e7"></a> `Sm100FmhaGenKernelWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L183)

<a id="rule-2d3f2559fe8c3"></a> `Sm100FmhaGenKernelWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L183)

<a id="rule-396adcd668639"></a> `Sm100FmhaGenKernelWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L184)

<a id="rule-d34a8d4cd3582"></a> `Sm100FmhaGenKernelWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L184)

<a id="rule-a87828a16be7d"></a> `Sm100FmhaGenKernelWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L184)

<a id="rule-9abe7863e78ef"></a> `Sm100FmhaGenKernelWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L184)

<a id="rule-6b9859c727e8a"></a> `Sm100FmhaGenKernelWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `NumWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L184)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
