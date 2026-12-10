# SM120 · 内核配置如何取值（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e44f646a3f44b"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L136)

<a id="rule-afb93d8b39bd7"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L136)

<a id="rule-1755d0ef692f6"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L136)

<a id="rule-40b13f707459c"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L136)

<a id="rule-310e846f293b1"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L130)

<a id="rule-4fc1503be547a"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L130)

<a id="rule-871b69a27740e"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L130)

<a id="rule-a93761bba02ef"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L130)

<a id="rule-3e66568d2f535"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L143)

<a id="rule-fad3a224cc397"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L137)

<a id="rule-e6418df077d2c"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L143)

<a id="rule-a6e65c3fa471e"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L143)

<a id="rule-416f77442cced"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L143)

<a id="rule-be23372a8bfff"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L137)

<a id="rule-971966becfe8a"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L137)

<a id="rule-b036c6d8031aa"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L137)

<a id="rule-b0bead1fc654e"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L144)

<a id="rule-bd3ba4bde56f1"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L138)

<a id="rule-81fcb51813445"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L144)

<a id="rule-ece714ed1ed57"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L144)

<a id="rule-d2ca9e28587ef"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L144)

<a id="rule-e9441e5524933"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L138)

<a id="rule-459e6f02e8e7d"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L138)

<a id="rule-b0d95f672ce2f"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L138)

<a id="rule-8a7cc6a3d14c8"></a> `ComputeTraits<MT, ComputeMode::BF16>`。tile 配置 `ACC_TILES` 取 `N_V_CHUNKS * NT_PER_WARP_XV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L221)

<a id="rule-8a481e3cb837c"></a> `ComputeTraits<MT, ComputeMode::BF16>`。warp 配置 `NT_PER_WARP_XV` 取 `V_CHUNK / 8 / N_MATH_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L220)

<a id="rule-8fe2efa06185a"></a> `ComputeTraits<MT, ComputeMode::BF16>`。步幅 `V_TRANS_STRIDE` 取 `BI + 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L218)

<a id="rule-68a948fe95365"></a> `ComputeTraits<MT, ComputeMode::BF16>`。步幅 `W_FP8_STRIDE` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L219)

<a id="rule-8542ebcfa892f"></a> `ComputeTraits<MT, ComputeMode::FP8>`。tile 配置 `ACC_TILES` 取 `N_V_CHUNKS * NT_PER_WARP_XV`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L209)

<a id="rule-10a77554fe627"></a> `ComputeTraits<MT, ComputeMode::FP8>`。warp 配置 `NT_PER_WARP_XV` 取 `V_CHUNK / 8 / N_MATH_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L208)

<a id="rule-e11fce28a726c"></a> `ComputeTraits<MT, ComputeMode::FP8>`。步幅 `V_TRANS_STRIDE` 取 `BI + 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L206)

<a id="rule-bbaae8c62d5e4"></a> `ComputeTraits<MT, ComputeMode::FP8>`。步幅 `W_FP8_STRIDE` 取 `BI + 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L207)

<a id="rule-1bf8be1833a82"></a> `Consumer`。warp 数 `nbMathWarps` 取 `nbMathWarpsB`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1023)

<a id="rule-6eae4e4dd34eb"></a> `Consumer`。访存 swizzle `nbWarpOutSwizzleBuf` 取 `nbMathWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1031)

<a id="rule-0372aa8e6a823"></a> `DeltaSCorrection`。块配置 `BlockMean` 取 `Traits::BlockMean`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/delta_correction.cuh#L30)

<a id="rule-582ea5e3abbc0"></a> `DeltaSCorrection`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/delta_correction.cuh#L32)

<a id="rule-c2ba2bb850887"></a> `DeltaSCorrection`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/delta_correction.cuh#L33)

<a id="rule-ce6cac9983dc5"></a> `DenseGemmKernel.__init__`。MMA 组织 `mma_atom_mn` 取 `(self.mma_tile_shape_mnk[0], self.mma_tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L240)

<a id="rule-59495009a9980"></a> `DenseGemmKernel.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L227)

<a id="rule-7d9bb8e451b4b"></a> `DenseGemmKernel.__init__`。tile 配置 `self.epi_tile` 取 `(mma_tiler_mn[0], mma_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L228)

<a id="rule-c1e92830ce787"></a> `DenseGemmKernel.__init__`。tile 配置 `self.tiled_mma` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L248)

<a id="rule-53ffda980a1d5"></a> `DenseGemmKernel.__init__`。几何形状 `self.mma_tile_shape_mnk` 取 `(mma_tiler_mn[1], mma_tiler_mn[0], tile_k) if swap_ab else self.tile_shape_mnk`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L218)

<a id="rule-d6659038edd21"></a> `DenseGemmKernel.__init__`。几何形状 `self.sfa_tile_shape_mk` 取 `(max(128, mma_tiler_mn[0]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L223)

<a id="rule-9f29fd46d1ea3"></a> `DenseGemmKernel.__init__`。几何形状 `self.sfb_tile_shape_nk` 取 `(max(128, mma_tiler_mn[1]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L225)

<a id="rule-ac893390058c2"></a> `DenseGemmKernel.__init__`。几何形状 `self.tile_shape_mnk` 取 `(mma_tiler_mn[0], mma_tiler_mn[1], tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L217)

<a id="rule-0d9f3edad6535"></a> `DenseGemmKernel.__init__`。坐标布局 `self.a_smem_layout_staged` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L266)

<a id="rule-ba73116f82f59"></a> `DenseGemmKernel.__init__`。坐标布局 `self.b_smem_layout_staged` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L267)

<a id="rule-6fa8de7aa3ffc"></a> `DenseGemmKernel.__init__`。坐标布局 `self.epi_smem_layout_staged` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L268)

<a id="rule-6e119a1c59eca"></a> `DenseGemmKernel.__init__`。块配置 `self.sfa_tiles_per_block` 取 `self.sfa_tile_shape_mk[0] // mma_tiler_mn[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L224)

<a id="rule-2a69831ad8528"></a> `DenseGemmKernel.__init__`。块配置 `self.sfb_tiles_per_block` 取 `self.sfb_tile_shape_nk[0] // mma_tiler_mn[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L226)

<a id="rule-02522cbbe0d0d"></a> `DenseGemmKernel.__init__`。寄存器项 `self.load_register_requirement` 取 `40`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L280)

<a id="rule-51807a2055281"></a> `DenseGemmKernel.__init__`。寄存器项 `self.mma_register_requirement` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L281)

<a id="rule-449c6d24404d5"></a> `DenseGemmKernel.__init__`。线程数 `self.num_threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L257)

<a id="rule-b51284e50d1d6"></a> `DenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `(self.num_mma_warps + 1) * self.num_threads_per_warp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L258)

<a id="rule-1fc3f1fe48ef6"></a> `DenseGemmKernel.__init__`。分支 `mma_atom_mn in ((16, 64), (16, 128))`。warp 数 `self.num_mma_warps` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L251)

<a id="rule-429f041ddf1d4"></a> `DenseGemmKernel.__init__`。分支 `mma_atom_mn in ((16, 64), (16, 128))`。几何形状 `self.atom_shape` 取 `(1, 2, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L242)

<a id="rule-6250888407f95"></a> `DenseGemmKernel.__init__`。分支 `tile_k is None`。tile 配置 `tile_k` 取 `sf_vec_size * 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L216)

<a id="rule-3f800b150bf4b"></a> `DenseGemmKernel.__init__`。分支 `非（mma_atom_mn in ((16, 64), (16, 128))）；mma_atom_mn in ((32, 64), (32, 128))`。warp 数 `self.num_mma_warps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L253)

<a id="rule-06c5d03bf7200"></a> `DenseGemmKernel.__init__`。分支 `非（mma_atom_mn in ((16, 64), (16, 128))）；mma_atom_mn in ((32, 64), (32, 128))`。几何形状 `self.atom_shape` 取 `(2, 2, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L244)

<a id="rule-dfadb6c53431d"></a> `DenseGemmKernel.__init__`。分支 `非（mma_atom_mn in ((16, 64), (16, 128))）；非（mma_atom_mn in ((32, 64), (32, 128))）`。warp 数 `self.num_mma_warps` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L255)

<a id="rule-ee693ce3e5510"></a> `DenseGemmKernel.__init__`。分支 `非（mma_atom_mn in ((16, 64), (16, 128))）；非（mma_atom_mn in ((32, 64), (32, 128))）`。几何形状 `self.atom_shape` 取 `(4, 2, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L246)

<a id="rule-8fa0e26a194a2"></a> `DenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2309)

<a id="rule-fca755a0dda74"></a> `DenseGemmKernel._compute_stages`。scale factor 配置 `sf_bytes_per_stage` 取 `cute.size(cute.filter_zeros(sfa_smem_layout).shape) * sf_dtype.width // 8 + cute.size(cute.filter_zeros(sfb_smem_layout).shape) * sf_dtype.width // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2194)

<a id="rule-c2d81d9763fd6"></a> `DenseGemmKernel._get_layoutSFA_TV`。tile 配置 `atile` 取 `(None, (cute.make_layout(shape=(cute.size(thr_layout_vmnk[1]), cute.size(thr_layout_vmnk[2])), stride=(1, 0)), None))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L648)

<a id="rule-e7069e6485d0b"></a> `DenseGemmKernel._get_layoutSFA_TV`。分支 `非（tiled_mma.permutation_mnk is not None）`。几何形状 `tile_shape_mnk` 取 `tiled_mma.shape_mnk * tiled_mma.thr_layout_vmnk`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L641)

<a id="rule-a1e2b31826281"></a> `DenseGemmKernel._get_layoutSFB_TV`。tile 配置 `atile` 取 `(None, (cute.make_layout(shape=(cute.size(thr_layout_vmnk[1]), cute.size(thr_layout_vmnk[2])), stride=(0, 1)), None))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L682)

<a id="rule-0d038b5081079"></a> `DenseGemmKernel._get_layoutSFB_TV`。分支 `非（tiled_mma.permutation_mnk is not None）`。几何形状 `tile_shape_mnk` 取 `tiled_mma.shape_mnk * tiled_mma.thr_layout_vmnk`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L675)

<a id="rule-31a2bc600d59b"></a> `DenseGemmKernel._make_cpasync_tiled_copy`。几何形状 `t_shape_dim_1` 取 `tile_cols // async_copy_elems`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L715)

<a id="rule-42e0484d1b7aa"></a> `DenseGemmKernel._setup_attributes`。MMA 组织 `(mma_m, mma_n, mma_k)` 取 `(16, 8, self.mma_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L308)

<a id="rule-d23b7895ca66f"></a> `DenseGemmKernel._setup_attributes`。tile 配置 `self.num_m_tiles` 取 `self.mma_tile_shape_mnk[0] // (mma_m * atom_shape[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L309)

<a id="rule-57acf89a27da2"></a> `DenseGemmKernel._setup_attributes`。tile 配置 `self.num_n_tiles` 取 `self.mma_tile_shape_mnk[1] // (mma_n * atom_shape[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L310)

<a id="rule-819faa58a1700"></a> `DenseGemmKernel._setup_attributes`。块配置 `self.num_k_blocks` 取 `self.mma_tile_shape_mnk[2] // mma_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L311)

<a id="rule-b4cd49fe25468"></a> `DenseGemmKernel._thrfrg_SFA`。tile 配置 `a_tile` 取 `(cute.make_layout(atom_shape_mnk[0]), cute.make_layout(atom_shape_mnk[2]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L581)

<a id="rule-5b6616e350852"></a> `DenseGemmKernel._thrfrg_SFA`。tile 配置 `t_tile` 取 `(permutation_mnk[0], permutation_mnk[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L577)

<a id="rule-206f78f1d6796"></a> `DenseGemmKernel._thrfrg_SFA`。tile 配置 `thr_tile` 取 `(None, (cute.make_layout(cute.size(thr_layout_vmnk[1])), cute.make_layout(cute.size(thr_layout_vmnk[3]))))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L591)

<a id="rule-930491a4c079a"></a> `DenseGemmKernel._thrfrg_SFB`。tile 配置 `a_tile` 取 `(cute.make_layout(atom_shape_mnk[1]), cute.make_layout(atom_shape_mnk[2]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L614)

<a id="rule-b640831eeee9b"></a> `DenseGemmKernel._thrfrg_SFB`。tile 配置 `t_tile` 取 `(permutation_mnk[1], permutation_mnk[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L610)

<a id="rule-189b71d58ddad"></a> `DenseGemmKernel._thrfrg_SFB`。tile 配置 `thr_tile` 取 `(None, (cute.make_layout(cute.size(thr_layout_vmnk[2])), cute.make_layout(cute.size(thr_layout_vmnk[3]))))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L624)

<a id="rule-3c21f7c58af64"></a> `DenseGemmKernel.kernel`。分支 `cutlass.const_expr(self.split_k_slices > 1)`。tile 配置 `k_tile_start` 取 `Int32(block_idx[1]) * Int32(k_tiles_per_split)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1140)

<a id="rule-a79728740fd72"></a> `DenseGemmKernel.kernel`。分支 `cutlass.const_expr(self.split_k_slices > 1)`。tile 配置 `k_tiles_per_split` 取 `k_tile_cnt // self.split_k_slices`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1139)

<a id="rule-4cdd3ef8e3094"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sfa_tile_offset` 取 `tile_coord_mnl[0] % self.sfa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1240)

<a id="rule-b57f4a789f658"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sfb_tile_offset` 取 `tile_coord_mnl[1] % self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1241)

<a id="rule-179adcb21cf8a"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `k_block_next` 取 `0 if k_block_idx + 1 == num_k_blocks else k_block_idx + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1371)

<a id="rule-7ec8ce673325a"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `k_block_next` 取 `0 if k_block_idx + 1 == num_k_blocks else k_block_idx + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1450)

<a id="rule-4fb6232d5ed3d"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps；cutlass.const_expr(not self.swap_ab)`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1630)

<a id="rule-a1fc29e6adf9f"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps；cutlass.const_expr(not self.swap_ab)`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n // mma_tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1631)

<a id="rule-4d9ea0999b276"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps；cutlass.const_expr(not self.swap_ab)`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1637)

<a id="rule-360aad0b400b1"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps；cutlass.const_expr(not self.swap_ab)`。MMA 组织 `mma_n` 取 `epi_n * MmaNPerEpiN + mma_n_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1636)

<a id="rule-3d4ccfe9aedd2"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps；cutlass.const_expr(not self.swap_ab)`。tile 配置 `mma_tile_m` 取 `self.tile_shape_mnk[0] // cute.size(tRS_rAcc, mode=[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1612)

<a id="rule-31aa36d75212b"></a> `DenseGemmKernel.kernel`。分支 `warp_idx < self.num_mma_warps；cutlass.const_expr(not self.swap_ab)`。tile 配置 `mma_tile_n` 取 `self.tile_shape_mnk[1] // cute.size(tRS_rAcc, mode=[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1613)

<a id="rule-c679b69d827a8"></a> `DenseGemmKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `k_tile_global` 取 `k_tile_start + mainloop_producer_state.count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1898)

<a id="rule-439ac5b9082c2"></a> `DenseGemmKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id；cutlass.const_expr(self.load_path == 'cpasync')`。tile 配置 `cpasync_sfa_tile_coord_m` 取 `tile_coord_mnl[0] // self.sfa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1886)

<a id="rule-29331616573cb"></a> `DenseGemmKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id；cutlass.const_expr(self.load_path == 'cpasync')`。tile 配置 `cpasync_sfb_tile_coord_n` 取 `tile_coord_mnl[1] // self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1889)

<a id="rule-9291eddc9df3b"></a> `DenseGemmKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id；cutlass.const_expr(self.load_path == 'tma' and (not self.use_m1_non_tma_sfa))`。tile 配置 `sfa_tile_coord_m` 取 `tile_coord_mnl[0] // self.sfa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1876)

<a id="rule-2bddb5b05b489"></a> `DenseGemmKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id；cutlass.const_expr(self.load_path == 'tma')`。tile 配置 `sfb_tile_coord_n` 取 `tile_coord_mnl[1] // self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1881)

<a id="rule-5523e5330b08b"></a> `DenseGemmKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id；非（cutlass.const_expr(self.load_path == 'cpasync')）；cutlass.const_expr(self.use_m1_non_tma_sfa)`。参与组或分组 `scale_group` 取 `linear - m_local * Int32(scale_groups_per_k_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2101)

<a id="rule-894466fe9300b"></a> `DenseGemmKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id；非（cutlass.const_expr(self.load_path == 'cpasync')）；cutlass.const_expr(self.use_m1_non_tma_sfa)`。参与组或分组 `scale_groups_per_k_tile` 取 `self.tile_shape_mnk[2] // self.sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2091)

<a id="rule-574d7e40b1a59"></a> `DeviceGemmMxfp8GemmSm120_`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。A 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L88)

<a id="rule-47f9884a46b3a"></a> `DeviceGemmMxfp8GemmSm120_`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。B 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L92)

<a id="rule-b465c6f5203e3"></a> `DeviceGemmMxfp8GemmSm120_`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。C 以元素计的对齐数等于 128 除以 `OutElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L97)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
