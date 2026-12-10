# cute.make_tiled_copy_S · 调用时的参数与作用域

按 S 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-24e6dd16431e68"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_C_Atom`。 [dense_gemm_bf16_fp4_blackwell.py 第 919 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L919)

<a id="args-14dd97dd951482"></a> `DenseGemmKernel.kernel`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_C_Atom`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1582)

<a id="args-e31caf6d938a16"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：copy atom为 `atom_v_s2r`，目标分片/映射为 `tiled_shared_inp_r2t`。 [gated_delta_net_chunked.py 第 3312 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3312)

<a id="args-40b1c4a1201894"></a> `GemmActMixin.epi_make_aux_out_tiled_copy_r2s`：copy atom为 `copy_atom_aux_out_r2s`，目标分片/映射为 `tiled_copy_r2s`。 [gemm_act.py 第 104 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L104)

<a id="args-cad57adaa5089d"></a> `GemmGatedSm120Mixin.epi_make_aux_out_tiled_copy_r2s`：copy atom为 `copy_atom_aux_out_r2s`，目标分片/映射为 `tiled_copy_aux_out_c_atom`。 [gemm_act.py 第 340 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L340)

<a id="args-df8c5cbed7100f"></a> `GemmSm90.epilog_smem_load_and_partition`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_copy_C_atom`。 [gemm_sm90.py 第 1189 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1189)

<a id="args-7e9e92f08c23c4"></a> `GemmSm90.epilog_smem_store_and_partition`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_C_atom`。 [gemm_sm90.py 第 1169 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1169)

<a id="args-bf9478651cba14"></a> `MoEDynamicKernel.kernel`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_C_Atom`。 [moe_dynamic_kernel.py 第 1852 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1852)

<a id="args-8f1d685fe39903"></a> `MoEMicroKernel.kernel`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_C_Atom`。 [moe_micro_kernel.py 第 1534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1534)

<a id="args-ad61bd42cabce1"></a> `MoEStaticKernel.kernel`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_C_Atom`。 [moe_static_kernel.py 第 1461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1461)

<a id="args-c349b84acf8966"></a> `SSDKernel.pre_inter_smem_store_and_partition_b`：copy atom为 `copy_atom_r2s_b`，目标分片/映射为 `tiled_s2r_b`。 [ssd_kernel.py 第 4042 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4042)

<a id="args-4366385245b585"></a> `get_smem_store_epi`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_copy_C_atom`。 [copy_utils.py 第 615 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L615)

[返回cute.make_tiled_copy_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
