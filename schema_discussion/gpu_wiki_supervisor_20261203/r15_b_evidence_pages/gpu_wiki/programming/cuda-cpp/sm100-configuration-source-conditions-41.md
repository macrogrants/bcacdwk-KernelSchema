# SM100 · 内核配置如何取值（41）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ce01e05bacdd3"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPV` 取 `StagesQK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L135)

<a id="rule-d7ba654d2d10f"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPV` 取 `StagesQK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L135)

<a id="rule-54d77c120c691"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPV` 取 `StagesQK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L135)

<a id="rule-e8c20f9f6fb81"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPV` 取 `StagesQK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L128)

<a id="rule-b54686048e0eb"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPageTable` 取 `kIsCpAsync ? StagesPV : 1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L146)

<a id="rule-ec6edcb351e6f"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPageTable` 取 `kIsCpAsync ? StagesPV : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L154)

<a id="rule-e0c4f80b7db42"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPageTable` 取 `kIsCpAsync ? StagesPV : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L154)

<a id="rule-dd8346477480b"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPageTable` 取 `kIsCpAsync ? StagesPV : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L154)

<a id="rule-8c302d9c72f2b"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPageTable` 取 `kIsCpAsync ? StagesPV : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L154)

<a id="rule-958d386e0750f"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesPageTable` 取 `kIsCpAsync ? StagesPV : 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L146)

<a id="rule-f04b17163f505"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesQK` 取 `24 / sizeof(Element)`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L111)

<a id="rule-bde906795065b"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesQK` 取 `24 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L116)

<a id="rule-4a8b94e05e83d"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesQK` 取 `24 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L116)

<a id="rule-dc9cb91469ec7"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesQK` 取 `24 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L116)

<a id="rule-7420e04248eeb"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesQK` 取 `24 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L116)

<a id="rule-a84ebd9cfb214"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。流水级数 `StagesQK` 取 `24 / sizeof(Element)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L111)

<a id="rule-667e511eca82b"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `256`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L65)

<a id="rule-a3708f07fdb86"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L76)

<a id="rule-96d376c718258"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L76)

<a id="rule-75921ed06eefc"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L76)

<a id="rule-efe936b463037"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `256`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L76)

<a id="rule-e9034e00e759d"></a> `Sm100FmhaMlaKernelTmaWarpspecialized`。线程数 `MaxThreadsPerBlock` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L65)

<a id="rule-be84f7ed9e8ba"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`。分支 `条件分支 (epilogue_args.ptr_o_acc != nullptr)`。对齐要求 `AlignmentOutAcc` 取 `128 / cute::sizeof_bits_v<ElementOutAcc>`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1711)

<a id="rule-163c07029ca09"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`。分支 `条件分支 (epilogue_args.ptr_o_acc != nullptr)`。对齐要求 `AlignmentOutAcc` 取 `128 / cute::sizeof_bits_v<ElementOutAcc>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1711)

<a id="rule-fffc8adc3e3c4"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`。分支 `条件分支 (split_kv > 1)`。对齐要求 `AlignmentOutAcc` 取 `128 / cute::sizeof_bits_v<ElementOutAcc>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1846)

<a id="rule-8c9014401ba55"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`。分支 `条件分支 (split_kv > 1)`。对齐要求 `AlignmentOutAcc` 取 `128 / cute::sizeof_bits_v<ElementOutAcc>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1845)

<a id="rule-45394a0121425"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`。分支 `条件分支 (split_kv > 1)`。对齐要求 `AlignmentOutAcc` 取 `128 / cute::sizeof_bits_v<ElementOutAcc>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1845)

<a id="rule-f6c1a1024c0b5"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`。分支 `条件分支 (split_kv > 1)`。对齐要求 `AlignmentOutAcc` 取 `128 / cute::sizeof_bits_v<ElementOutAcc>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1842)

<a id="rule-588ae3670c586"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_lse_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1949)

<a id="rule-f8885d5a88be6"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_lse_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1948)

<a id="rule-6a5791d75704b"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_lse_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1948)

<a id="rule-332b08b17a398"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_lse_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1945)

<a id="rule-31e77038e3f45"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2013)

<a id="rule-d66994142b5dd"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2012)

<a id="rule-c711acb0f515e"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2012)

<a id="rule-96c65a0a7cb16"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`。线程数 `kNumThreads` 取 `kNumComputeWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2009)

<a id="rule-acd0dad6e28c6"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/sm100_fmha_mla_tma_warpspecialized.hpp#L1545)

<a id="rule-355a7971e38aa"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1677)

<a id="rule-84afdbb4c1e44"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1676)

<a id="rule-52ea833773750"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1676)

<a id="rule-6d5bb84c238c3"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1673)

<a id="rule-d0450150ededd"></a> `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`。对齐要求 `AlignmentS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1545)

<a id="rule-8d566137d9e0d"></a> `Sm100FmhaMlaReductionKernel`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L53)

<a id="rule-e7ec69b47e170"></a> `Sm100FmhaMlaReductionKernel`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_reduction.hpp#L46)

<a id="rule-4e7313e4c9bed"></a> `Sm100FmhaMlaReductionKernel`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L52)

<a id="rule-524e498701ade"></a> `Sm100FmhaMlaReductionKernel`。线程数 `MaxThreadsPerBlock` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_reduction.hpp#L45)

<a id="rule-e686a2186973b"></a> `Sm100FmhaMlaReductionKernel::operator()`。分支 `条件分支 (warp_idx == 0)`。线程布局 `kNLsePerThread` 取 `cute::ceil_div(kMaxSplits, 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L127)

<a id="rule-c43be75af0490"></a> `Sm100FmhaMlaReductionKernel::operator()`。分支 `条件分支 (warp_idx == 0)`。线程布局 `kNLsePerThread` 取 `cute::ceil_div(kMaxSplits, 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/kernel/sm100_fmha_mla_reduction.hpp#L115)

<a id="rule-006cf5f1a5cb6"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-91504ba08f372"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L114)

<a id="rule-2f2a352d4fc5c"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L114)

<a id="rule-2f37ffcb7b9e9"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L114)

<a id="rule-a9c1bafcbc7ab"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsCorrection` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L114)

<a id="rule-ffa8630139fab"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-a4ffbc13d5373"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-c6b241ac208d5"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-8a9b65b8098b3"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-5ce04871b3fc0"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-c40ee944f5473"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-43f4347ba86bb"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-ac4dea081ff38"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-647702b38da52"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-58acff388d251"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-2c9e5f78bb33f"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L114)

<a id="rule-d3d7fa53e40a8"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L113)

<a id="rule-a451943c94853"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L113)

<a id="rule-4715185e5330a"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L113)

<a id="rule-f150cf8dd5a4e"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarpsSoftmax` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L113)

<a id="rule-a6f611a06fd6a"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L125)

<a id="rule-d0caef9b03537"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L124)

<a id="rule-db499a860ccb1"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L124)

<a id="rule-702d6ea2e209a"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L124)

<a id="rule-1f5ef550239aa"></a> `Sm100MlaFwdCtxKernelWarpspecializedSchedule`。warp 数 `NumWarps` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L124)

<a id="rule-15e28a2916889"></a> `Sm100MlaFwdLoadTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L71)

<a id="rule-0169a1ebb35b3"></a> `Sm100MlaFwdLoadTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L71)

<a id="rule-57b7d14fc82d0"></a> `Sm100MlaFwdLoadTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L71)

<a id="rule-f01d435b3a4e0"></a> `Sm100MlaFwdLoadTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L72)

<a id="rule-a3b54a5d2658c"></a> `Sm100MlaFwdLoadTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L72)

<a id="rule-f682da64adee6"></a> `Sm100MlaFwdLoadTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L72)

<a id="rule-435eae2944139"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L124)

<a id="rule-fd58b1b5499dc"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L124)

<a id="rule-c882e6ce054a0"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。warp 数 `NumWarpsEpilogue` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L124)

<a id="rule-4c2bbb1d18d4b"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L125)

<a id="rule-6dab179ddefdd"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L125)

<a id="rule-44a546e095419"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。warp 数 `NumWarpsLoad` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L125)

<a id="rule-bf4ffba038b01"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="rule-166566709d7cf"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="rule-db8826eb8849d"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="rule-f04c9d28f2bc7"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `StageCountK + StageCountV`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L79)

<a id="rule-70cf01bcaa5c6"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `StageCountK + StageCountV`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L79)

<a id="rule-899fcfc997943"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountKV` 取 `StageCountK + StageCountV`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L79)

<a id="rule-bcf11d117a88a"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountK` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-89d10d65488a8"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountK` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-81b3f7970c974"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountK` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="rule-f7fde1283badf"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L76)

<a id="rule-23e2dc06f9894"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L76)

<a id="rule-6be9c443bab20"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountQ` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L76)

<a id="rule-f34667565abf6"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountV` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L78)

<a id="rule-bcd374561d418"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountV` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L78)

<a id="rule-8346c722c6943"></a> `Sm100MlaFwdMainloopTmaWarpspecialized`。流水级数 `StageCountV` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L78)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
