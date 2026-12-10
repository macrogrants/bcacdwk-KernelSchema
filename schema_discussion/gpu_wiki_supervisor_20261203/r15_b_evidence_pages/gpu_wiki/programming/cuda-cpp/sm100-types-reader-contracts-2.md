# SM100 · 专用类型的来源（2）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-406de07ee01c00"></a> `OpClassTag = cutlass::arch::OpClassBlockScaledSparseTensorOp`。运算类 `OpClassTag` 在此特化采用 `arch::OpClassBlockScaledSparseTensorOp`。 [sm100_bssp_gemm_mxf8_mxf4_f32_f16_f16_q_tnt.cu 第 80 行等 12 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf8_mxf4_f32_f16_f16_q_tnt.cu#L80)

<a id="read-35fa997fe5c9a7"></a> `OpClassTag = cutlass::arch::OpClassBlockScaledSparseTensorOp`。运算类 `OpClassTag` 在此特化采用 `arch::OpClassBlockScaledSparseTensorOp`。 [sm100_bssp_gemm_mxf8_mxf8_f32_f32_f32_q_tnn.cu 第 80 行等 6 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf8_mxf8_f32_f32_f32_q_tnn.cu#L80)

<a id="read-702ebdb9f889ce"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L114)

<a id="read-1c04cf3cc65095"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 113 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L113)

<a id="read-3ec29b5103d2c9"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L113)

<a id="read-10b9581707cff3"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 115 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L115)

<a id="read-5cd74e1b3b40d9"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 114 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L114)

<a id="read-acea1c7878ea9a"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 114 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L114)

<a id="read-0e34d103d62069"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 114 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flash-attention-4/full/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L114)

<a id="read-ac19df2eb21949"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 114 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L114)

<a id="read-80b0340d49b55a"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L114)

<a id="read-4f75d5c7afcc1f"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L113)

<a id="read-3b144b8a95b1b8"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 113 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L113)

<a id="read-6863c73b15d2e7"></a> `Schedule = cutlass::gemm::KernelTmaWarpSpecialized1SmSm100`。任务分发或静态调度 `Schedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 113 行](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L113)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
