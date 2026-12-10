# PORTABLE · 内核配置如何取值（53）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9b2971bff058d"></a> `Flash_bwd_kernel_traits`。线程数 `kGmemThreadsPerRow` 取 `kBlockKSmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L296)

<a id="rule-835255775357c"></a> `Flash_bwd_kernel_traits`。线程数 `kNThreads` 取 `kNWarps * 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L180)

<a id="rule-0f884ba50cfd1"></a> `Flash_fwd_kernel_traits`。warp 数 `kNWarps` 取 `kNWarps_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L63)

<a id="rule-5f6bb8663040d"></a> `Flash_fwd_kernel_traits`。块配置 `kBlockKGmem` 取 `kHeadDim % 128 == 0 ? 128 : (kHeadDim % 64 == 0 ? 64 : 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L71)

<a id="rule-3d2322703200f"></a> `Flash_fwd_kernel_traits`。块配置 `kBlockKSmem` 取 `kHeadDim % 64 == 0 ? 64 : 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L70)

<a id="rule-eec3e8ac45c68"></a> `Flash_fwd_kernel_traits`。块配置 `kBlockM` 取 `kBlockM_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L66)

<a id="rule-8777db59cee58"></a> `Flash_fwd_kernel_traits`。块配置 `kBlockN` 取 `kBlockN_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L67)

<a id="rule-ab703657d3f1e"></a> `Flash_fwd_kernel_traits`。线程数 `kGmemThreadsPerRow` 取 `kBlockKSmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L118)

<a id="rule-b286d8a1c2842"></a> `Flash_fwd_kernel_traits`。线程数 `kNThreads` 取 `kNWarps * 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L64)

<a id="rule-b73b40053eb16"></a> `Fp4GemmSm100`。数据类型 `SF_DTYPE` 取 `at::ScalarType::Float8_e4m3fn`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L215)

<a id="rule-63d92fbff3f1b"></a> `Fp4GemmSm100`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `AlignmentA` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L66)

<a id="rule-23892776b71e3"></a> `Fp4GemmSm100`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `AlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L71)

<a id="rule-adc7c41dbe91e"></a> `Fp4GemmSm100`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L79)

<a id="rule-f8afb298ca709"></a> `Fp4GemmSm100`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L78)

<a id="rule-0d1d868f2ba8a"></a> `Fp8Gemm`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `TILE_M * TILE_K * sizeof(ElementA)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L625)

<a id="rule-77371b182f338"></a> `Fp8Gemm`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `TILE_N * TILE_K * sizeof(ElementB)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L626)

<a id="rule-1655b918bb506"></a> `Fp8Gemm`。几何形状 `MAX_SHAPE_K` 取 `20480`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L621)

<a id="rule-afd566ca7ff5f"></a> `Fp8Gemm`。块配置 `BLOCK_SIZE` 取 `TILE_M == 64 ? 256 : 384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L661)

<a id="rule-2573fd481d25d"></a> `Fp8Gemm`。流水级数 `NUM_STAGES` 取 `NUM_OF_STAGES == 0 ? get_num_stages() : NUM_OF_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L660)

<a id="rule-4defa1fffa3cc"></a> `Fp8Gemm`。缩放项 `IS_UNIFORM_SCALE_B` 取 `ScaleGranNB % TILE_N == 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L627)

<a id="rule-df6cb203ff663"></a> `Fp8Gemm::make_2d_tma_scales_a_desc`。对齐要求 `alignment` 取 `tma_alignment_bytes / sizeof(T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L784)

<a id="rule-4f90fb0fc352a"></a> `Fp8Gemm::make_2d_tma_scales_a_desc`。对齐要求 `tma_alignment_bytes` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L783)

<a id="rule-7e7e3ea932109"></a> `FusedAddRMSNormKernel.__call__`。tile 配置 `tiler_mn` 取 `(self.rows_per_block, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L205)

<a id="rule-56118bb33a313"></a> `FusedAddRMSNormKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L99)

<a id="rule-5d5348d85a029"></a> `FusedAddRMSNormKernel.__init__`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L91)

<a id="rule-805be2459d9d6"></a> `FusedAddRMSNormKernel.__init__`。分支 `self.copy_bits >= 32`。tile 配置 `tile_bytes_2` 取 `2 * self.rows_per_block * self.cols_per_tile * elem_bytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L102)

<a id="rule-2c80455ddd9d9"></a> `FusedAddRMSNormKernel._estimate_smem_bytes`。tile 配置 `cols_per_tile` 取 `vec_size * num_vec_blocks * threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L156)

<a id="rule-021410826cdf9"></a> `FusedAddRMSNormKernel._estimate_smem_bytes`。tile 配置 `tile_bytes` 取 `2 * rows_per_block * cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L158)

<a id="rule-eaea6fe8a5759"></a> `FusedAddRMSNormKernel._estimate_smem_bytes`。块配置 `rows_per_block` 取 `num_threads // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L147)

<a id="rule-bff07edbcff2b"></a> `FusedAddRMSNormKernel._smem_size_in_bytes`。分支 `self.use_async_copy`。tile 配置 `tile_bytes` 取 `2 * self.rows_per_block * self.cols_per_tile * (self.dtype.width // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L171)

<a id="rule-8599147c411a5"></a> `FusedAddRMSNormKernel._smem_size_in_bytes`。分支 `非（self.use_async_copy）`。tile 配置 `tile_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L175)

<a id="rule-48c54548f6270"></a> `FusedAddRMSNormQuantKernel.__call__`。tile 配置 `tiler_mn` 取 `(self.rows_per_block, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L520)

<a id="rule-6ed94a45dd995"></a> `FusedAddRMSNormQuantKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L471)

<a id="rule-3546f87d6e6a5"></a> `FusedAddRMSNormQuantKernel.__init__`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L463)

<a id="rule-a0002ad1b0c11"></a> `FusedAddRMSNormQuantKernel.__init__`。分支 `self.H_per_cta > 8192 and self.num_threads < 256`。线程数 `self.num_threads` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L462)

<a id="rule-36b4baf661198"></a> `FusedAddRMSNormQuantKernel.__init__`。分支 `self.copy_bits >= 32`。tile 配置 `tile_bytes_2` 取 `2 * self.rows_per_block * self.cols_per_tile * elem_bytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L474)

<a id="rule-acc9f03205231"></a> `FusedAddRMSNormQuantKernel._smem_size_in_bytes`。分支 `self.use_async_copy`。tile 配置 `tile_bytes` 取 `2 * self.rows_per_block * self.cols_per_tile * (self.dtype.width // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L484)

<a id="rule-db66e1d0f63bf"></a> `FusedAddRMSNormQuantKernel._smem_size_in_bytes`。分支 `非（self.use_async_copy）`。tile 配置 `tile_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L488)

<a id="rule-376291720aa2e"></a> `FusedAddRMSNormQuantKernel.kernel`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L734)

<a id="rule-e8323f16206ce"></a> `FusedDenseFunc.forward`。几何形状 `(batch_shape, n)` 取 `(total_x.shape[:-1], total_x.shape[-1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/fused_dense.py#L57)

<a id="rule-b1f3c79b8cf75"></a> `FusedMLP.forward`。数据类型 `dtype` 取 `x.dtype if not torch.is_autocast_enabled() else torch.get_autocast_gpu_dtype()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/fused_dense.py#L581)

<a id="rule-9d2e07a90076b"></a> `FusedMLPFunc.forward`。几何形状 `(batch_shape, n)` 取 `(total_x.shape[:-1], total_x.shape[-1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/ops/fused_dense.py#L311)

<a id="rule-a9c2fbdff6452"></a> `Fused_Moe_Kernel_sm80`。tile 配置 `kMaxTileM` 取 `MaxTileM_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L30)

<a id="rule-d6c8942fb8091"></a> `Fused_Moe_Kernel_sm80`。tile 配置 `kTileK` 取 `TileK_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L32)

<a id="rule-f28e84d78b208"></a> `Fused_Moe_Kernel_sm80`。tile 配置 `kTileN` 取 `isGateActivation(activation_type_) ? TileN_ / 2 : TileN_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L31)

<a id="rule-55fb11397bd7c"></a> `Fused_Moe_Kernel_sm80`。流水级数 `kStages` 取 `Stages_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L33)

<a id="rule-ddf9fb3e51742"></a> `Fused_Moe_Kernel_sm80`。线程布局 `kThreadCount` 取 `BaseKernelTraits::kThreadCount`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L74)

<a id="rule-154cf168025b6"></a> `Fused_Moe_Kernel_sm80::run_device`。tile 配置 `kTileM` 取 `use_m16 ? (kTileM_size) : ((kTileM_size) == 16 ? 32 : (kTileM_size))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel.cuh#L94)

<a id="rule-77338a764483a"></a> `Fused_Moe_Kernel_traits_sm80`。tile 配置 `kTileK` 取 `(kTileM > 16) ? (TileK_) : (TileK_ >= 64 ? TileK_ : 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L105)

<a id="rule-658cac6dad38c"></a> `Fused_Moe_Kernel_traits_sm80`。tile 配置 `kTileM` 取 `TileM_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L103)

<a id="rule-c41bb061ca314"></a> `Fused_Moe_Kernel_traits_sm80`。tile 配置 `kTileN` 取 `TileN_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L104)

<a id="rule-8777ef47fe501"></a> `Fused_Moe_Kernel_traits_sm80`。warp 数 `kWarpsCount` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L109)

<a id="rule-58d67bc91509b"></a> `Fused_Moe_Kernel_traits_sm80`。对齐要求 `kAlignment` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L125)

<a id="rule-cdef6a919c2e6"></a> `Fused_Moe_Kernel_traits_sm80`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L102)

<a id="rule-f79afcaa6cdf7"></a> `Fused_Moe_Kernel_traits_sm80`。线程布局 `kThreadCount` 取 `kWarpsCount * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L110)

<a id="rule-533c08c9d3b3e"></a> `FusionOperation`。A 的元素对齐 `AlignmentAux` 取 `0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L72)

<a id="rule-eb6220460a23a"></a> `FusionOperation`。A 的元素对齐 `AlignmentAux` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L80)

<a id="rule-61d55945c914f"></a> `FusionOperation`。A 的元素对齐 `AlignmentAux` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L80)

<a id="rule-41b52e64d0250"></a> `FusionOperation`。A 的元素对齐 `AlignmentAux` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L79)

<a id="rule-f2838f0201bf4"></a> `FusionOperation`。B 的元素对齐 `AlignmentBias` 取 `0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L62)

<a id="rule-10ad0b364ffed"></a> `FusionOperation`。B 的元素对齐 `AlignmentBias` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L69)

<a id="rule-fc557a5c2fcb3"></a> `FusionOperation`。B 的元素对齐 `AlignmentBias` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L69)

<a id="rule-12c556397ba38"></a> `FusionOperation`。B 的元素对齐 `AlignmentBias` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L68)

<a id="rule-cd400082a2b2e"></a> `FusionOperation`。对齐要求 `AlignmentScalar` 取 `0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L58)

<a id="rule-ab749b3f00557"></a> `FusionOperation`。对齐要求 `AlignmentScalar` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L63)

<a id="rule-1aa9333beeb58"></a> `FusionOperation`。对齐要求 `AlignmentScalar` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L63)

<a id="rule-2900b2b50f4e7"></a> `FusionOperation`。对齐要求 `AlignmentScalar` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L62)

<a id="rule-ed31a4883ac93"></a> `FusionOperation`。缩放项 `IsBlockScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L89)

<a id="rule-fde6da30330da"></a> `FusionOperation`。缩放项 `IsBlockScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L89)

<a id="rule-e119fadaeee44"></a> `FusionOperation`。缩放项 `IsBlockScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L88)

<a id="rule-5c9efc8a16a87"></a> `FusionOperation`。缩放项 `IsPerColScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L66)

<a id="rule-50ae3acceb209"></a> `FusionOperation`。缩放项 `IsPerColScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L66)

<a id="rule-5c8197a9ac2a5"></a> `FusionOperation`。缩放项 `IsPerColScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L65)

<a id="rule-6631f886b640b"></a> `FusionOperation`。缩放项 `IsPerRowScaleSupported` 取 `false`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L60)

<a id="rule-92fe903eceaa7"></a> `FusionOperation`。缩放项 `IsPerRowScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L65)

<a id="rule-4cc6230448d86"></a> `FusionOperation`。缩放项 `IsPerRowScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L65)

<a id="rule-7dc2cccc67896"></a> `FusionOperation`。缩放项 `IsPerRowScaleSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L64)

<a id="rule-89b78a2510686"></a> `FusionOperation`。缩放项 `IsScaleFactorSupported` 取 `false`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L59)

<a id="rule-14685f04055ea"></a> `FusionOperation`。缩放项 `IsScaleFactorSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L64)

<a id="rule-f41a00b09f429"></a> `FusionOperation`。缩放项 `IsScaleFactorSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L64)

<a id="rule-96ad682d5996b"></a> `FusionOperation`。缩放项 `IsScaleFactorSupported` 取 `false`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L63)

<a id="rule-37f866c5897e9"></a> `GPTLMHeadModel.__init__`。缩放项 `self.output_scale` 取 `mup_output_multiplier * mup_width_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/models/gpt.py#L598)

<a id="rule-92125660d8d1f"></a> `Gemm.__init__`。tile 配置 `self._tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/gemm.py#L275)

<a id="rule-2e2957132fdd8"></a> `Gemm.__init__`。tile 配置 `self._tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/gemm.py#L278)

<a id="rule-62c879c065516"></a> `Gemm.__init__`。tile 配置 `self._tile_description` 取 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/gemm.py#L278)

<a id="rule-8576e2cf57bf0"></a> `Gemm.__init__`。坐标布局 `layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/gemm.py#L229)

<a id="rule-07baf30168a18"></a> `Gemm.__init__`。坐标布局 `layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/gemm.py#L232)

<a id="rule-29d0758adcf5c"></a> `Gemm.__init__`。坐标布局 `layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/gemm.py#L232)

<a id="rule-38415d70c752c"></a> `Gemm._reset_operations`。坐标布局 `layout_comb` 取 `(self._layout_a, self._layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/gemm.py#L284)

<a id="rule-e1a75b801d406"></a> `Gemm._reset_operations`。坐标布局 `layout_comb` 取 `(self._layout_a, self._layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/gemm.py#L287)

<a id="rule-d3459f4c28bf7"></a> `Gemm._reset_operations`。坐标布局 `layout_comb` 取 `(self._layout_a, self._layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/gemm.py#L287)

<a id="rule-27405ea739329"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_A` 取 `self.batched_stride_A * DataTypeSize[self.element_A] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L257)

<a id="rule-33fa04a6ca1c8"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_A` 取 `self.batched_stride_A * DataTypeSize[self.element_A] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L260)

<a id="rule-512169662ff4a"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_A` 取 `self.batched_stride_A * DataTypeSize[self.element_A] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L260)

<a id="rule-f0df270fdde9c"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_B` 取 `self.batched_stride_B * DataTypeSize[self.element_B] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L258)

<a id="rule-2c0e3bd37ea1e"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_B` 取 `self.batched_stride_B * DataTypeSize[self.element_B] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L261)

<a id="rule-d2c1d5ddc4e29"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_B` 取 `self.batched_stride_B * DataTypeSize[self.element_B] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L261)

<a id="rule-c3133a9e1bdcc"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_C` 取 `self.batched_stride_C * DataTypeSize[self.element_C] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L259)

<a id="rule-cb2a6b8708cee"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_C` 取 `self.batched_stride_C * DataTypeSize[self.element_C] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L262)

<a id="rule-7fef72604eeb6"></a> `GemmArguments2x.__init__`。分支 `gemm_mode == GemmUniversalMode.Array`。步幅 `stride_C` 取 `self.batched_stride_C * DataTypeSize[self.element_C] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L262)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
