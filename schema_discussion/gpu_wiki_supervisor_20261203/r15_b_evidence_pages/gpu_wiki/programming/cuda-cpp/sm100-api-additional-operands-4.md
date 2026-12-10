# SM100 · 算法实参和分发对象（4）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-77d268d0ec92b82"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(32), tcgen05.Unpack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2317)

<a id="operand-5c1685aa6ac69fb"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_kv`。选择 TMEM load/store 可重复的次数，必须与寄存器分片和访问形状匹配。实参 `8`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2295)

<a id="operand-d37127b8cf46d85"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_kv`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `tcgen05.Repetition(8), tcgen05.Unpack.UNPACK_32b_IN_16b`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2295)

<a id="operand-de0282e72e8078b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a_tensor, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L404)

<a id="operand-d84b5b0da7a155b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b_tensor, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L418)

<a id="operand-481d78a9d01d169"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfa_op, sfa_tensor, sfa_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L434)

<a id="operand-ecfea50ffb33ca9"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `sfb_op, sfb_tensor, sfb_smem_layout, self.mma_tiler_sfb, tiled_mma_sfb, self.cluster_layout_sfb_vmnk.shape, internal_type=cutlass.Int16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L451)

<a id="operand-cdd3d2e9b221506"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。向上对齐到给定粒度后再分配或切块。实参 `self.mma_inst_shape_mnk[1], 128`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L165)

<a id="operand-49b7c0b32303a23"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L651)

<a id="operand-3fc82555aa76297"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L710)

<a id="operand-b51489a376b421a"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。实参 `aligned=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L714)

<a id="operand-48469df4e23464f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L898)

<a id="operand-d6348bc79ba8174"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1373)

<a id="operand-906e84bf21f9450"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1451)

<a id="operand-034b9ebfe0363e1"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `'async.shared', space='cta'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1474)

<a id="operand-c94fe50d6c161c2"></a> `Sm100BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `self.cta_group`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1565)

<a id="operand-1a587002098ecdf"></a> `fwd_epilogue_t2r_kk`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/fwd_helpers.hpp#L592)

<a id="operand-f16c4df07bbb0b7"></a> `fwd_epilogue_t2r_qk`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/fwd_helpers.hpp#L538)

<a id="operand-6cc44dfea61e146"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, ComposedLayout{gather_layout, offset, matrix_layout}`。 [源中调用或条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/gather_tensor.hpp#L163)

<a id="operand-aeac48589e1dd65"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, shape, stride`。 [源中调用或条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/gather_tensor.hpp#L165)

<a id="operand-804fe362b9288c2"></a> `make_sm100_accumulator`。把给定指针/引擎和布局组成 view。实参 `accumulators_tmp.data(), shape(accumulators_tmp), replace<3>( stride(accumulators_tmp), Int<(256 - size<1>(EpilogueTile{})) * stride<0, 1>(accumulators_tmp.layout())>{})`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_tmem_helper.hpp#L64)

<a id="operand-d4ea080befe7825"></a> `make_sm100_accumulator`。把给定指针/引擎和布局组成 view。实参 `accumulators_tmp.data(), shape(accumulators_tmp), replace<3>( stride(accumulators_tmp), Int<(256 - size<1>(EpilogueTile{})) * stride<0, 1>(accumulators_tmp.layout())>{})`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_tmem_helper.hpp#L64)

<a id="operand-922dbd769d712c1"></a> `mma_ws_ss_m64n128_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), a_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L249)

<a id="operand-0affafbadfac7d8"></a> `mma_ws_ss_m64n128_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), b_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L250)

<a id="operand-e4789b3487780c9"></a> `mma_ws_ss_m64n128_k_k_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), a_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L272)

<a id="operand-e5aea88b7afbe33"></a> `mma_ws_ss_m64n128_k_k_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), b_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L273)

<a id="operand-79d8f320466c704"></a> `mma_ws_ss_m64n128_mn_mn_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), a_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L295)

<a id="operand-4b6ab82116d95ff"></a> `mma_ws_ss_m64n128_mn_mn_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), b_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L296)

<a id="operand-1db16cc1504d9fe"></a> `mma_ws_ss_m64n64_k_k_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), a_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L318)

<a id="operand-58ec8add2993449"></a> `mma_ws_ss_m64n64_k_k_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), b_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L319)

<a id="operand-6ee12089212f400"></a> `mma_ws_ss_m64n64_mn_mn_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), a_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L341)

<a id="operand-96e17d962e30f6f"></a> `mma_ws_ss_m64n64_mn_mn_call`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), b_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L342)

<a id="operand-8c77ddc73f1038d"></a> `sm100_bf16_bhd_hdr_bhr`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L411)

<a id="operand-c0798a58f2fd645"></a> `sm100_bf16_bhr_hdr_bhd`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L363)

<a id="operand-2cefd1d39075fd5"></a> `sm100_bf16_gemm`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L128)

<a id="operand-bad25845e717e36"></a> `sm100_bf16_k_grouped_gemm`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L315)

<a id="operand-d91c7bab9c9de81"></a> `sm100_fp8_fp4_mega_moe`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_mega_moe.hpp#L225)

<a id="operand-ddae3f04719edad"></a> `sm100_m_grouped_bf16_gemm_contiguous`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L197)

<a id="operand-615cdfd83914c6e"></a> `sm100_m_grouped_bf16_gemm_masked`。按给定生成器填入输出范围。实参 `args`。 [源中调用或条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_bf16_gemm.hpp#L252)

<a id="operand-19f0d374dd52479"></a> `to_underlying_arguments`。向上对齐到给定粒度后再分配或切块。实参 `ceil_div(size<0>(problem_size), size<0>(tile_shape)), size<0>(cluster_shape)`。 [源中调用或条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/fmha_tile_scheduler.hpp#L121)

[返回SM100 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-14ced4b88)
