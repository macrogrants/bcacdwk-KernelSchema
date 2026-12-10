# SM100 · 内核配置如何取值（40）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f40968415865f"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L70)

<a id="rule-4773a400c43b7"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L70)

<a id="rule-f9620e8edbfcc"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L70)

<a id="rule-a72e50044ed0b"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L70)

<a id="rule-40564512c642d"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L70)

<a id="rule-53f524f85bbe8"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L71)

<a id="rule-40448a6e390ee"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L71)

<a id="rule-bc58d1e28c37e"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L71)

<a id="rule-858cee0424d29"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L71)

<a id="rule-77b886c8d55f1"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L71)

<a id="rule-5c4a551192bd4"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L72)

<a id="rule-a53049f29f4de"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L72)

<a id="rule-780e0675401ed"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L72)

<a id="rule-1166fb2a70a54"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L72)

<a id="rule-4707fcd55bff6"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L72)

<a id="rule-bc54ad9cb1b4c"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L69)

<a id="rule-02ed863f54db8"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L69)

<a id="rule-ac95f38566510"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L69)

<a id="rule-f67202e8ae5a3"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L69)

<a id="rule-e09cb5b084938"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L69)

<a id="rule-cfb6087085ca6"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L79)

<a id="rule-e88062ce867b9"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L79)

<a id="rule-ca020ca6a0bbc"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L79)

<a id="rule-274016cdfccd4"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L79)

<a id="rule-c1386e437e97e"></a> `Sm100FmhaGenKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `12`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L79)

<a id="rule-4d4e5a5819fb8"></a> `Sm100FmhaGenMainloopWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L95)

<a id="rule-d882052630fa2"></a> `Sm100FmhaGenMainloopWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L95)

<a id="rule-eb868f9197d33"></a> `Sm100FmhaGenMainloopWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L95)

<a id="rule-f3cf7b26ab50b"></a> `Sm100FmhaGenMainloopWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L95)

<a id="rule-e80b252b45677"></a> `Sm100FmhaGenMainloopWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L95)

<a id="rule-9098a5c793f2b"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountKV` 取 `256 * 11 / get<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L88)

<a id="rule-509e1ebac97da"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountKV` 取 `256 * 11 / get<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L88)

<a id="rule-a900171223159"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountKV` 取 `256 * 11 / get<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L88)

<a id="rule-932612e70568e"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountKV` 取 `256 * 11 / get<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L88)

<a id="rule-ed60d9b3f4cf0"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountKV` 取 `256 * 11 / get<1>(TileShape{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L88)

<a id="rule-ffe627158af9f"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountQ` 取 `get<1>(TileShape{}) == 256 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L87)

<a id="rule-6c101df96d8b4"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountQ` 取 `get<1>(TileShape{}) == 256 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L87)

<a id="rule-2b1aa3d12dc30"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountQ` 取 `get<1>(TileShape{}) == 256 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L87)

<a id="rule-a3f1e2c88b3c3"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountQ` 取 `get<1>(TileShape{}) == 256 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L87)

<a id="rule-08f4c7d9e3428"></a> `Sm100FmhaGenMainloopWarpspecialized`。流水级数 `StageCountQ` 取 `get<1>(TileShape{}) == 256 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L87)

<a id="rule-1e2e165dafac8"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L807)

<a id="rule-0e5d8aa68c356"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L795)

<a id="rule-95463fadad80a"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L795)

<a id="rule-563da777c1454"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L795)

<a id="rule-0bd382f2e6bff"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L795)

<a id="rule-a998b7a8c0e5b"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L904)

<a id="rule-918bb484bd206"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L892)

<a id="rule-ed2f92b157885"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L892)

<a id="rule-8e720eb0d017d"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L892)

<a id="rule-46708b44d0d1d"></a> `Sm100FmhaGenMainloopWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L892)

<a id="rule-1f6e7675c52b0"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumComputeWarps` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L89)

<a id="rule-7ab2d8cc3eca0"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumComputeWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L99)

<a id="rule-146477f880bbe"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumComputeWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L99)

<a id="rule-95953bc0894f9"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumComputeWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L99)

<a id="rule-4f72968dc111c"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumComputeWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L99)

<a id="rule-0293baa85a8ac"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumComputeWarps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L89)

<a id="rule-2656dd34a34b2"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumLoadWarps` 取 `kIsCpAsync ? 2 : 1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L90)

<a id="rule-3ac3521f509fa"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumLoadWarps` 取 `kIsCpAsync ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L100)

<a id="rule-46fc27e0b2722"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumLoadWarps` 取 `kIsCpAsync ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L100)

<a id="rule-e9d44702986b1"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumLoadWarps` 取 `kIsCpAsync ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L100)

<a id="rule-bc2304143157a"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumLoadWarps` 取 `kIsCpAsync ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L100)

<a id="rule-975c861716f95"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kNumLoadWarps` 取 `kIsCpAsync ? 2 : 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L90)

<a id="rule-48cd931bcfa44"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kWarpsInN` 取 `kIs2Sm ? 2 : 1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L87)

<a id="rule-69e8775bd63ed"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kWarpsInN` 取 `kIs2Sm ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L97)

<a id="rule-aaf38c2d06267"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kWarpsInN` 取 `kIs2Sm ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L97)

<a id="rule-93c5aee9f9c75"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kWarpsInN` 取 `kIs2Sm ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L97)

<a id="rule-c4c9a492b3cac"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kWarpsInN` 取 `kIs2Sm ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L97)

<a id="rule-ed5e55f923f7e"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。warp 数 `kWarpsInN` 取 `kIs2Sm ? 2 : 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L87)

<a id="rule-6f4e7abe7b5d2"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L66)

<a id="rule-0153d1aa188ad"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L77)

<a id="rule-88ccfee65ceb5"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L77)

<a id="rule-366ed87a8081e"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L77)

<a id="rule-17ba992b16145"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L77)

<a id="rule-4e996910d7e81"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L66)

<a id="rule-e27626cba220e"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `AlignmentOut` 取 `128 / sizeof_bits_v<ElementOut>`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L108)

<a id="rule-09432973b1c0e"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `AlignmentOut` 取 `128 / sizeof_bits_v<ElementOut>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L113)

<a id="rule-a2c2772cf138d"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `AlignmentOut` 取 `128 / sizeof_bits_v<ElementOut>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L113)

<a id="rule-cb6b708a66909"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `AlignmentOut` 取 `128 / sizeof_bits_v<ElementOut>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L113)

<a id="rule-19f34e074dfb7"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `AlignmentOut` 取 `128 / sizeof_bits_v<ElementOut>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L113)

<a id="rule-f395c8f49a169"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `AlignmentOut` 取 `128 / sizeof_bits_v<ElementOut>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L108)

<a id="rule-0490b04b460a1"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L107)

<a id="rule-f640cb7cf2e97"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L112)

<a id="rule-14a2652e172f2"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L112)

<a id="rule-a0818d0382494"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L112)

<a id="rule-2b1649fbc79c4"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L112)

<a id="rule-10f4b6d16baef"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L107)

<a id="rule-91645efec0730"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierEpilogue` 取 `(int) cutlass::arch::ReservedNamedBarriers::EpilogueBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L204)

<a id="rule-a96451f57c6fd"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierEpilogue` 取 `(int) cutlass::arch::ReservedNamedBarriers::EpilogueBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L204)

<a id="rule-e042cea6900a9"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierEpilogue` 取 `(int) cutlass::arch::ReservedNamedBarriers::EpilogueBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L204)

<a id="rule-bc9d7be0e6053"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierEpilogue` 取 `(int) cutlass::arch::ReservedNamedBarriers::EpilogueBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L204)

<a id="rule-097220660f419"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierExchange` 取 `(int) cutlass::arch::ReservedNamedBarriers::TransformBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L201)

<a id="rule-20442cf74e2c3"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierExchange` 取 `(int) cutlass::arch::ReservedNamedBarriers::TransformBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L201)

<a id="rule-2571620ab8bfa"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierExchange` 取 `(int) cutlass::arch::ReservedNamedBarriers::TransformBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L201)

<a id="rule-1610419166388"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierExchange` 取 `(int) cutlass::arch::ReservedNamedBarriers::TransformBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L201)

<a id="rule-eb6d6f60d1f93"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierTmemDealloc` 取 `(int) cutlass::arch::ReservedNamedBarriers::TmemAllocBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L206)

<a id="rule-9dd33a596557c"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierTmemDealloc` 取 `(int) cutlass::arch::ReservedNamedBarriers::TmemAllocBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L206)

<a id="rule-5deb846f25a18"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierTmemDealloc` 取 `(int) cutlass::arch::ReservedNamedBarriers::TmemAllocBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L206)

<a id="rule-8e4e4d6b70510"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。屏障 `kNamedBarrierTmemDealloc` 取 `(int) cutlass::arch::ReservedNamedBarriers::TmemAllocBarrier`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L206)

<a id="rule-35bc884ee926d"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPV` 取 `StagesQK`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L128)

<a id="rule-60151aab3feb9"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPV` 取 `StagesQK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L135)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
