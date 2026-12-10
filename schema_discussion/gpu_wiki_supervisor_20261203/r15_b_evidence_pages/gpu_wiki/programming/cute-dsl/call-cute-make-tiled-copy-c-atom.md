# cute.make_tiled_copy_C_atom · 调用时的参数与作用域

按 C_atom 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7399f651c21c31"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：copy atom为 `copy_atom_C`，目标分片/映射为 `tiled_mma`。 [dense_gemm_bf16_fp4_blackwell.py 第 917 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L917)

<a id="args-53eafa960c7b5f"></a> `DenseGemmKernel.kernel`：copy atom为 `copy_atom_C`，目标分片/映射为 `tiled_mma`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1578 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1578)

<a id="args-ed77a2b30b5b9d"></a> `GemmGatedSm120Mixin.epi_make_aux_out_tiled_copy_r2s`：copy atom为 `copy_atom_postact_c`，目标分片/映射为 `tiled_mma_gated_postact`。 [gemm_act.py 第 337 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L337)

<a id="args-6f1658039313a9"></a> `GemmSm90.epilog_smem_copy_atom`：copy atom为 `copy_atom_C`，目标分片/映射为 `tiled_mma`。 [gemm_sm90.py 第 1150 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1150)

<a id="args-fc9e6c07f8737c"></a> `MoEDynamicKernel.kernel`：copy atom为 `copy_atom_C`，目标分片/映射为 `tiled_mma`。 [moe_dynamic_kernel.py 第 1851 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1851)

<a id="args-8ed26cc93c2219"></a> `MoEMicroKernel.kernel`：copy atom为 `copy_atom_C`，目标分片/映射为 `tiled_mma`。 [moe_micro_kernel.py 第 1533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1533)

<a id="args-b7dfaf7baed68d"></a> `MoEStaticKernel.kernel`：copy atom为 `copy_atom_C`，目标分片/映射为 `tiled_mma`。 [moe_static_kernel.py 第 1460 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1460)

<a id="args-cb7723121352ed"></a> `epilog_smem_copy_atom`：copy atom为 `copy_atom_C`，目标分片/映射为 `tiled_mma`。 [copy_utils.py 第 600 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L600)

[返回cute.make_tiled_copy_C_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
