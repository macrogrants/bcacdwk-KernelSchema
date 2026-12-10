# PORTABLE · 内核配置如何取值（87）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ba9b5e00ac334"></a> `MXFP4QuantizeLinearKernel.kernel`。分支 `非（cutlass.const_expr(self.use_4t_per_sf)）`。步幅 `stride` 取 `grid_dim_x * sf_blocks_per_tb`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L317)

<a id="rule-1105e3f38ed49"></a> `MXFP4QuantizeSwizzledKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // MXFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L412)

<a id="rule-60627ae9f7716"></a> `MXFP4QuantizeSwizzledKernel.__init__`。线程数 `self._threads_per_sf` 取 `_4T_THREADS_PER_SF if use_4t_per_sf else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L416)

<a id="rule-a7cce6e344430"></a> `MXFP4QuantizeSwizzledKernel.__init__`。线程数 `self.threads_per_row` 取 `self.num_sf_blocks_per_row * self._threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L420)

<a id="rule-958b1819ac630"></a> `MXFP4QuantizeSwizzledKernel.__init__`。分支 `self.threads_per_row <= self.num_threads`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L424)

<a id="rule-d99e4f12bc0e0"></a> `MXFP4QuantizeSwizzledKernel.__init__`。分支 `非（self.threads_per_row <= self.num_threads）`。块配置 `self.rows_per_block` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L427)

<a id="rule-53b71b563a7c4"></a> `MXFP4QuantizeSwizzledKernel.kernel`。分支 `cutlass.const_expr(self.needs_col_loop)；cutlass.const_expr(self.use_4t_per_sf)`。块配置 `col_units_per_block` 取 `num_threads // _threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L498)

<a id="rule-091828a07c394"></a> `MXFP4QuantizeSwizzledKernel.kernel`。分支 `cutlass.const_expr(self.needs_col_loop)；cutlass.const_expr(self.use_4t_per_sf)`。线程布局 `thread_in_sf` 取 `tidx % _threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L497)

<a id="rule-84038a09aaa63"></a> `MXFP4QuantizeSwizzledKernel.kernel`。分支 `非（cutlass.const_expr(self.needs_col_loop)）`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L630)

<a id="rule-c20bff01ce44d"></a> `MXFP4QuantizeSwizzledKernel.kernel`。分支 `非（cutlass.const_expr(self.needs_col_loop)）；cutlass.const_expr(self.use_4t_per_sf)`。线程布局 `thread_in_sf` 取 `local_tidx % _threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L635)

<a id="rule-f03f1483b1b2e"></a> `MXFP8QuantizeLinearKernel`。warp 数 `WARPS_PER_BLOCK` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L172)

<a id="rule-41ea663b2018e"></a> `MXFP8QuantizeLinearKernel.__call__`。线程数 `threads_per_block` 取 `self.WARPS_PER_BLOCK * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L209)

<a id="rule-294018e00c074"></a> `MXFP8QuantizeLinearKernel.__init__`。块配置 `self.SF_BLOCKS_PER_TB` 取 `self.WARPS_PER_BLOCK * self._sf_blocks_per_warp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L194)

<a id="rule-7e1fc6ed72413"></a> `MXFP8QuantizeLinearKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L197)

<a id="rule-5372ba1344fd4"></a> `MXFP8QuantizeLinearKernel.kernel`。warp 配置 `sf_idx_in_warp` 取 `lane_idx // threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L242)

<a id="rule-22e55fa81f434"></a> `MXFP8QuantizeLinearKernel.kernel`。warp 配置 `warp_idx` 取 `tidx // WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L235)

<a id="rule-30788cec31c57"></a> `MXFP8QuantizeLinearKernel.kernel`。块配置 `sf_blocks_per_tb` 取 `self.WARPS_PER_BLOCK * sf_blocks_per_warp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L245)

<a id="rule-90146ae7daa25"></a> `MXFP8QuantizeLinearKernel.kernel`。线程布局 `thread_elem_offset` 取 `thread_in_sf * elts_per_thread`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L258)

<a id="rule-dd7e95fcf00f9"></a> `MXFP8QuantizeLinearKernel.kernel`。线程布局 `thread_in_sf` 取 `lane_idx % threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L243)

<a id="rule-b28ad5616de67"></a> `MXFP8QuantizeSwizzledKernel.__call__`。线程数 `threads_per_block` 取 `self.warps_per_block * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L427)

<a id="rule-e42aec42d53d8"></a> `MXFP8QuantizeSwizzledKernel.__init__`。块配置 `col_units_per_block` 取 `threads_per_block // self._threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L392)

<a id="rule-2889cfae74d95"></a> `MXFP8QuantizeSwizzledKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `K // SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L384)

<a id="rule-5eda8ffc3d1f6"></a> `MXFP8QuantizeSwizzledKernel.__init__`。线程数 `self.threads_per_row` 取 `self.num_sf_blocks_per_row * self._threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L395)

<a id="rule-a909b1bdb7cf6"></a> `MXFP8QuantizeSwizzledKernel.__init__`。线程数 `threads_per_block` 取 `self.warps_per_block * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L391)

<a id="rule-fb4ef40d27d17"></a> `MXFP8QuantizeSwizzledKernel.__init__`。分支 `self.num_sf_blocks_per_row <= col_units_per_block`。块配置 `self.rows_per_block` 取 `col_units_per_block // self.num_sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L400)

<a id="rule-c1e99f71d8550"></a> `MXFP8QuantizeSwizzledKernel.__init__`。分支 `非（self.num_sf_blocks_per_row <= col_units_per_block）`。块配置 `self.rows_per_block` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L403)

<a id="rule-b3993e71b871e"></a> `MXFP8QuantizeSwizzledKernel.kernel`。分支 `cutlass.const_expr(self.needs_col_loop)`。块配置 `col_units_per_block` 取 `threads_per_block // _threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L474)

<a id="rule-b89c3302355c5"></a> `MXFP8QuantizeSwizzledKernel.kernel`。分支 `cutlass.const_expr(self.needs_col_loop)`。线程布局 `thread_in_unit` 取 `tidx % _threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L472)

<a id="rule-e76b7f12d2f9a"></a> `MXFP8QuantizeSwizzledKernel.kernel`。分支 `cutlass.const_expr(self.needs_col_loop)`。线程数 `threads_per_block` 取 `self.warps_per_block * WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L473)

<a id="rule-f5ecb70252221"></a> `MXFP8QuantizeSwizzledKernel.kernel`。分支 `非（cutlass.const_expr(self.needs_col_loop)）`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L594)

<a id="rule-0fbe0d5e203d0"></a> `MXFP8QuantizeSwizzledKernel.kernel`。分支 `非（cutlass.const_expr(self.needs_col_loop)）`。线程布局 `thread_in_unit` 取 `local_tidx % _threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L597)

<a id="rule-c8555764dd1e6"></a> `MainloopSm100TmaUmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L122)

<a id="rule-b2941cdff9869"></a> `MainloopSm100TmaUmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L123)

<a id="rule-bbedb2f1cd343"></a> `MainloopSm100TmaUmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L107)

<a id="rule-224c74b740bea"></a> `MainloopSm100TmaUmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L122)

<a id="rule-a58123caf7cc2"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水模式 `PipelineAsyncMmaStages` 取 `PipelineAsyncMmaStages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L75)

<a id="rule-75568e7852a6c"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水模式 `PipelineAsyncMmaStages` 取 `PipelineAsyncMmaStages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L75)

<a id="rule-932ad3d5c9e23"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水模式 `PipelineAsyncMmaStages` 取 `PipelineAsyncMmaStages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L75)

<a id="rule-1930cc846e08f"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水模式 `PipelineAsyncMmaStages` 取 `PipelineAsyncMmaStages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L75)

<a id="rule-2314980f32c53"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L72)

<a id="rule-3c9e1d69a188f"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L72)

<a id="rule-5080e97d0b251"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/dispatch_policy.hpp#L72)

<a id="rule-10eb4d079feba"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/dispatch_policy.hpp#L72)

<a id="rule-4a9d594e3934b"></a> `MajorTypeCD`。MMA 组织 `MMajor` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L88)

<a id="rule-98297baa1876b"></a> `MatmulHeuristics._layout_from_cutlass`。坐标布局 `lh_layout` 取 `input_layouts + '_' + str('ROW_MAJOR' if full_layout_str[-1] == 't' else 'COL_MAJOR')`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics_provider.py#L77)

<a id="rule-90759b5e9f508"></a> `MatmulHeuristics._layout_from_cutlass`。坐标布局 `lh_layout` 取 `input_layouts + '_' + str('ROW_MAJOR' if full_layout_str[-1] == 't' else 'COL_MAJOR')`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics_provider.py#L128)

<a id="rule-61d81ad28bc1a"></a> `MatmulHeuristics._layout_from_cutlass`。坐标布局 `lh_layout` 取 `input_layouts + '_' + str('ROW_MAJOR' if full_layout_str[-1] == 't' else 'COL_MAJOR')`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/heuristics_provider.py#L77)

<a id="rule-283edde09484b"></a> `MatmulHeuristics.get_configs`。cluster 配置 `r['cluster_k']` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics_provider.py#L155)

<a id="rule-21c4ec16062a7"></a> `MatmulHeuristics.get_configs`。cluster 配置 `r['cluster_k']` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics_provider.py#L210)

<a id="rule-cd53bcd0cd4f3"></a> `MatmulHeuristics.get_configs`。cluster 配置 `r['cluster_k']` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/heuristics_provider.py#L155)

<a id="rule-5bf89b5c6f913"></a> `MatrixInverse64x64`。尺寸 `MATRIX_SIZE` 取 `64`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L47)

<a id="rule-b1581de55c947"></a> `MatrixInverse64x64`。线程数 `THREADS_PER_CTA` 取 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L49)

<a id="rule-60278162f5cfc"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`。tile 配置 `mma_tiler` 取 `(16, 16, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L342)

<a id="rule-f718eed8bf9d2"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`。几何形状 `mma_atom_shape` 取 `(16, 8, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L341)

<a id="rule-167ca603407aa"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。tile 配置 `mma_tiler1` 取 `(16, 16, 32)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L457)

<a id="rule-7aeb2e9baed5b"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。tile 配置 `mma_tiler2` 取 `(16, 32, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L458)

<a id="rule-18bc0bf18b1a5"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。warp 配置 `warp_id_wg` 取 `cute.arch.warp_idx() % 4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L448)

<a id="rule-d5e1ce2934f95"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`。几何形状 `mma_atom_shape` 取 `(16, 8, 16)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L456)

<a id="rule-33a69d9f93740"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8`。块配置 `actual_block_base` 取 `block_id % 4 * 8`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L145)

<a id="rule-3f5fa0103f440"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8`。缩放项 `row_scale` 取 `row[src_row] * cutlass.Float32(-1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L148)

<a id="rule-6cc19bc7b334e"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`。几何形状 `mma_atom_shape` 取 `(16, 8, 8)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L214)

<a id="rule-b76d51207201b"></a> `MatrixInverse64x64.kernel`。线程布局 `elements_per_thread` 取 `self.MATRIX_SIZE * self.MATRIX_SIZE // self.threads_per_cta`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L739)

<a id="rule-78083f8294299"></a> `MemBoundScaling`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程布局 `ITEMS_PER_THREAD` 取 `result.items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L164)

<a id="rule-95bf8f04e0b31"></a> `MemBoundScaling`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程数 `BLOCK_THREADS` 取 `result.block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L165)

<a id="rule-7e0bca5a3595a"></a> `MixedCommHandler.__init__`。warp 大小 `self.warp_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L480)

<a id="rule-3b3de753d9d5f"></a> `MixedCommHandler.__init__`。对齐要求 `workspace_alignment` 取 `16384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L554)

<a id="rule-b86060c8779c9"></a> `MixedGemmArchTraits`。线程布局 `ThreadblockK` 取 `LayoutDetails::ThreadblockK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L67)

<a id="rule-43df5854ec726"></a> `MixedGemmArchTraits`。线程布局 `ThreadblockK` 取 `LayoutDetails::ThreadblockK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L92)

<a id="rule-5ade74787fc57"></a> `MixedGemmArchTraits`。线程布局 `ThreadblockK` 取 `LayoutDetails::ThreadblockK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L117)

<a id="rule-61436e8554d4f"></a> `MixedGemmArchTraits`。线程布局 `ThreadblockK` 取 `LayoutDetails::ThreadblockK`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L143)

<a id="rule-82113c621871b"></a> `MixedGemmArchTraits<float, float, Arch>`。流水级数 `Stages` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L40)

<a id="rule-70f3df3d2eaee"></a> `MixedGemmArchTraits<float, float, Arch>`。线程布局 `ThreadblockK` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h#L48)

<a id="rule-554ea79a4f691"></a> `MixedGroupedGemmInputUtils`。所选模式 `KernelConversionMode` 取 `Collective::KernelConversionMode`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L157)

<a id="rule-f9d9f1c223bac"></a> `MixedGroupedGemmInputUtils`。缩放项 `ModeHasScales` 取 `Collective::ModeHasScales`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L158)

<a id="rule-bfa23615cbc9f"></a> `MixedGroupedGemmInputUtils`。缩放项 `UseScaleLookupTable` 取 `Collective::UseScaleLookupTable`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L159)

<a id="rule-3f9050cfa8a40"></a> `MixedGroupedGemmInputUtils::dequantize_A_kblock`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L446)

<a id="rule-7d1fdf2df571c"></a> `MixedInputUtils`。所选模式 `KernelConversionMode` 取 `Collective::KernelConversionMode`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L553)

<a id="rule-42e9b897a9801"></a> `MixedInputUtils`。所选模式 `KernelConversionMode` 取 `Collective::KernelConversionMode`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L553)

<a id="rule-0235af078f332"></a> `MixedInputUtils`。所选模式 `KernelConversionMode` 取 `Collective::KernelConversionMode`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L553)

<a id="rule-4ec641900be71"></a> `MixedInputUtils`。所选模式 `KernelConversionMode` 取 `Collective::KernelConversionMode`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L553)

<a id="rule-741c7434fdfac"></a> `MixedInputUtils`。所选模式 `KernelConversionMode` 取 `Collective::KernelConversionMode`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L545)

<a id="rule-7f74e0c36c68e"></a> `MixedInputUtils`。缩放项 `ModeHasScales` 取 `Collective::ModeHasScales`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L554)

<a id="rule-4d824739f6fb7"></a> `MixedInputUtils`。缩放项 `ModeHasScales` 取 `Collective::ModeHasScales`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L554)

<a id="rule-cf0d123d84fce"></a> `MixedInputUtils`。缩放项 `ModeHasScales` 取 `Collective::ModeHasScales`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L554)

<a id="rule-6c2c962edd8af"></a> `MixedInputUtils`。缩放项 `ModeHasScales` 取 `Collective::ModeHasScales`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L554)

<a id="rule-d9a29da362d37"></a> `MixedInputUtils`。缩放项 `ModeHasScales` 取 `Collective::ModeHasScales`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L546)

<a id="rule-4c7455fe06465"></a> `MixedInputUtils`。缩放项 `UseScaleLookupTable` 取 `Collective::UseScaleLookupTable`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L555)

<a id="rule-c77f450d5ea03"></a> `MixedInputUtils`。缩放项 `UseScaleLookupTable` 取 `Collective::UseScaleLookupTable`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L555)

<a id="rule-663fbb8ef202e"></a> `MixedInputUtils`。缩放项 `UseScaleLookupTable` 取 `Collective::UseScaleLookupTable`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L555)

<a id="rule-0cbd41c1752e8"></a> `MixedInputUtils`。缩放项 `UseScaleLookupTable` 取 `Collective::UseScaleLookupTable`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L555)

<a id="rule-1024ca0fea363"></a> `MixedInputUtils`。缩放项 `UseScaleLookupTable` 取 `Collective::UseScaleLookupTable`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L547)

<a id="rule-581bd28c8566e"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(size<0>(SmemLayoutScale{}) * size<1>(SmemLayoutScale{}) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L602)

<a id="rule-669679fc0ac23"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(size<0>(SmemLayoutScale{}) * size<1>(SmemLayoutScale{}) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L602)

<a id="rule-76568b3f300f9"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(size<0>(SmemLayoutScale{}) * size<1>(SmemLayoutScale{}) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L602)

<a id="rule-c14f539ac3c40"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(size<0>(SmemLayoutScale{}) * size<1>(SmemLayoutScale{}) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L602)

<a id="rule-c57d7423b77d7"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(size<0>(SmemLayoutScale{}) * size<1>(SmemLayoutScale{}) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L594)

<a id="rule-51fa778e8310b"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra_transform`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutScale{})) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L628)

<a id="rule-94b653001eb9a"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra_transform`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutScale{})) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L628)

<a id="rule-80d154c967af2"></a> `MixedInputUtils::compute_tma_transaction_bytes_extra_transform`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。缩放项 `scale_tx_bytes` 取 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutScale{})) * static_cast<uint32_t>(cute::sizeof_bits_v<ElementScale>))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L628)

<a id="rule-bd8580cddfbc6"></a> `MixedInputUtils::dequantize_A_kblock`。分支 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)`。数量 `num_elements` 取 `decltype(size(src))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L864)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
