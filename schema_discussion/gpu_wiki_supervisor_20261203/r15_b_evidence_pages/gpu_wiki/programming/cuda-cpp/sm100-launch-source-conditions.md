# SM100 · 实际启动几何

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-936c5aae23091"></a> `phase1`。启动 `kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `params.s_q, NUM_THREADS, smem_size, params.stream`；省略后两项时采用默认设置。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L669)

<a id="rule-548a98985ec93"></a> `::KernelTemplate<MODEL_TYPE>::run`。启动 `mla_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `dim3(params.s_q, params.num_sm_parts, 1), dim3(NUM_THREADS, 1, 1), smem_size, params.stream`；省略后两项时采用默认设置。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/kernel.cuh#L959)

<a id="rule-45ccdbd141726"></a> `::run_kda_fwd_intra_sm100_impl_dispatch`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dim, block_dim, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L363)

<a id="rule-7f39a5632c1d1"></a> `::run_kda_fwd_recomp_w_u_sm100_impl_dispatch`。启动 `kernel_fn`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid_dim, block_dim, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L497)

<a id="rule-0463532abf056"></a> `FMHA::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/device/fmha.hpp#L231)

<a id="rule-fbc9cf5612628"></a> `MLA::run`。分支 `条件分支 (!params.fmha_params.is_fused_reduction && params.reduction_params.split_kv > 1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/device/sm100_mla.hpp#L331)

<a id="rule-cbb4878d9e54e"></a> `MLA::run`。分支 `条件分支 (!params.fmha_params.is_fused_reduction && params.reduction_params.split_kv > 1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L331)

<a id="rule-4f99df4100f0d"></a> `MLA::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/device/sm100_mla.hpp#L318)

<a id="rule-4476af246827b"></a> `MLA::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L318)

<a id="rule-2590002c57f1e"></a> `MLA::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L276)

<a id="rule-ed6f39c7c3dbf"></a> `MLA::run`。分支 `条件分支 (params.reduction_params.split_kv > 1)`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/sm100_mla.hpp#L289)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
