# BLACKWELL · 实际启动几何

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-82adea95716ca"></a> `plan`。启动 `plan_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 256, 0, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/plan.cuh#L168)

<a id="rule-cd4273731f6c5"></a> `::fmha_bwd_reference_dK`。启动 `fmha_bwd_reference_dK_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L387)

<a id="rule-ed9519051d142"></a> `::fmha_bwd_reference_dK`。启动 `fmha_bwd_reference_dK_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L359)

<a id="rule-d7fcd0ef60300"></a> `::fmha_bwd_reference_dK`。启动 `fmha_bwd_reference_dK_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L387)

<a id="rule-8a2c0ca871c93"></a> `::fmha_bwd_reference_dQ`。启动 `fmha_bwd_reference_dQ_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L346)

<a id="rule-8b98744005d1b"></a> `::fmha_bwd_reference_dQ`。启动 `fmha_bwd_reference_dQ_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L332)

<a id="rule-c2bc7d0a6ef50"></a> `::fmha_bwd_reference_dQ`。启动 `fmha_bwd_reference_dQ_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L346)

<a id="rule-84bef62579066"></a> `::fmha_bwd_reference_dV`。启动 `fmha_bwd_reference_dV_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L428)

<a id="rule-20078dc9e190c"></a> `::fmha_bwd_reference_dV`。启动 `fmha_bwd_reference_dV_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L386)

<a id="rule-7a4abdd86edaf"></a> `::fmha_bwd_reference_dV`。启动 `fmha_bwd_reference_dV_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_bwd_reference.hpp#L428)

<a id="rule-22d2b77c6019e"></a> `::fmha_fwd_gen_reference`。启动 `fmha_fwd_gen_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/fmha_fwd_gen_reference.hpp#L181)

<a id="rule-f6a876a599d84"></a> `::fmha_fwd_gen_reference`。启动 `fmha_fwd_gen_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_fwd_gen_reference.hpp#L181)

<a id="rule-06c15fad1a89b"></a> `::fmha_mla_reference`。启动 `fmha_mla_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_mla_reference.hpp#L194)

<a id="rule-125eb3ce61e35"></a> `::fmha_mla_reference`。启动 `fmha_mla_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/fmha_mla_reference.hpp#L192)

<a id="rule-5424f164dd0d7"></a> `::fmha_mla_reference`。启动 `fmha_mla_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_mla_reference.hpp#L194)

<a id="rule-298e87c5b130b"></a> `::fmha_reference`。启动 `fmha_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/reference/fmha_fwd_reference.hpp#L160)

<a id="rule-850e270d9d3d8"></a> `::fmha_reference`。启动 `fmha_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/fmha_fwd_reference.hpp#L205)

<a id="rule-3b6e434f6dc30"></a> `::fmha_reference`。启动 `fmha_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/reference/fmha_fwd_reference.hpp#L205)

<a id="rule-5e2fe1a24cc17"></a> `::fmha_reference`。启动 `fmha_reference_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, shared_mem`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/fmha_fwd_reference.hpp#L192)

<a id="rule-b7f8721b061e9"></a> `::reference_abs_diff`。启动 `reference_abs_diff_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, grid`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L163)

<a id="rule-335bd7d7b17ef"></a> `::reference_abs_diff`。启动 `reference_abs_diff_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, grid`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L157)

<a id="rule-c18fe500489c1"></a> `::reference_abs_diff`。启动 `reference_abs_diff_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, grid`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L163)

<a id="rule-3bb4768a6ced4"></a> `::reference_rel_diff`。启动 `reference_rel_diff_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, grid`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L259)

<a id="rule-d5824fbe4ba69"></a> `::reference_rel_diff`。启动 `reference_rel_diff_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `block, grid`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/reference/reference_abs_error.hpp#L259)

<a id="rule-586fb5dfded66"></a> `::run`。分支 `编译分支 ((__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 8)))，条件分支 (options.iterations > 0)`。启动 `cutlass::delay_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream_arr[device_idx]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L759)

<a id="rule-7e4781448bae3"></a> `::run`。分支 `编译分支 ((__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 8)))，条件分支 (options.iterations > 0)`。启动 `cutlass::delay_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream_arr[device_idx]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L759)

<a id="rule-a7e42906a5f95"></a> `::run`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 8))，条件分支 (options.iterations > 0)`。启动 `cutlass::delay_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `1, 1, 0, stream_arr[device_idx]`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L754)

<a id="rule-702c251783ac5"></a> `FMHA::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/fmha.hpp#L226)

<a id="rule-5d501d57be9cf"></a> `FMHA::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/device/fmha.hpp#L226)

<a id="rule-6610d39ca4b0a"></a> `FMHA::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/device/fmha.hpp#L206)

<a id="rule-cca548a46ed59"></a> `SSD::run`。分支 `条件分支 (Kernel::ArchTag::kMinComputeCapability >= 90)，前项的 else 分支`。启动 `device_kernel`。按 CUDA 括号顺序，grid、block 及显式传入的动态共享字节、stream 为 `grid, block, smem_size, stream`；省略后两项时采用默认设置。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/device/ssd.hpp#L222)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
