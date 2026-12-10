# cute.make_layout · 调用时的参数与作用域（13）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-36de098618217c"></a> `_FullyFusedDeltaRuleSm120.__call__`：`(self.BLK_Q, AlphaProcessor.NUM_CHANNELS, self.alpha_beta_stage)`。 [delta_rule_sm120.py 第 1549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1549)

<a id="args-e56024446bd98a"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`(4, 1, 1)`。 [delta_rule_sm120.py 第 753 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L753)

<a id="args-4e4c758cb19d9c"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`(8, 1, 1)`。 [delta_rule_sm120.py 第 761 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L761)

<a id="args-463e279dd4be55"></a> `_FullyFusedDeltaRuleSm120.kernel`：`(1, 1, 1, 1)`。 [delta_rule_sm120.py 第 1800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1800)

<a id="args-deaa40c3e14863"></a> `_FullyFusedDeltaRuleSm120.kernel`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_sm120.py 第 1753 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1753)

<a id="args-a6f33d05eb13ce"></a> `_FullyFusedDeltaRuleSm120.kernel`：`(self.BLK_KV, self.alpha_beta_stage)`。 [delta_rule_sm120.py 第 1781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1781)

<a id="args-eda7e55c0bf656"></a> `_FullyFusedDeltaRuleSm120.kernel`：`(self.BLK_Q, AlphaProcessor.NUM_CHANNELS, self.alpha_beta_stage)`。 [delta_rule_sm120.py 第 1776 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1776)

<a id="args-5e17c43e22337e"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`1`。 [delta_rule_sm120.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L501)

<a id="args-4c24f84b866313"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`(8, 1, 1)`。 [delta_rule_sm120.py 第 1223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1223)

<a id="args-ba3a576d3f6778"></a> `_FullyFusedDeltaRuleSm90.__call__`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_sm90.py 第 1823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1823)

<a id="args-5fddf82b8dfd61"></a> `_FullyFusedDeltaRuleSm90.__call__`：`(self.BLK_KV, self.alpha_beta_stage)`。 [delta_rule_sm90.py 第 1833 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1833)

<a id="args-37e4ded1052824"></a> `_FullyFusedDeltaRuleSm90.__call__`：`(self.BLK_Q, AlphaProcessor.NUM_CHANNELS, self.alpha_beta_stage)`。 [delta_rule_sm90.py 第 1830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1830)

<a id="args-9e91813d337c85"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`(2, 1, 1)`。 [delta_rule_sm90.py 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L771)

<a id="args-a2dd6001cb8dfd"></a> `_FullyFusedDeltaRuleSm90.kernel`：`(1, 1, 1, 1)`。 [delta_rule_sm90.py 第 2102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2102)

<a id="args-27d324c4cbeb49"></a> `_FullyFusedDeltaRuleSm90.kernel`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_sm90.py 第 2041 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2041)

<a id="args-0ec92fd108e1bc"></a> `_FullyFusedDeltaRuleSm90.kernel`：`(self.BLK_KV, self.alpha_beta_stage)`。 [delta_rule_sm90.py 第 2069 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2069)

<a id="args-bc4721c9051f0b"></a> `_FullyFusedDeltaRuleSm90.kernel`：`(self.BLK_Q, AlphaProcessor.NUM_CHANNELS, self.alpha_beta_stage)`。 [delta_rule_sm90.py 第 2064 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2064)

<a id="args-0bacb265c76bcf"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`1`。 [delta_rule_sm90.py 第 490 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L490)

<a id="args-1323e753449d5d"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`：`(1, 1, 1)`。 [delta_rule_sm90.py 第 1596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1596)

<a id="args-a40037ad1f3efd"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`(2, 1, 1)`。 [delta_rule_sm90.py 第 1189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1189)

<a id="args-a76bd9bad2eb48"></a> `_Kernel.kernel`：`(M, N)`。 [test_ptx_umma_masked.py 第 213 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L213)

<a id="args-13d27917918adb"></a> `_Kernel.kernel`：`(M, N)`，`stride=(N, 1)`。 [test_ptx_umma_masked.py 第 225 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L225)

<a id="args-9fd2501f5adeb6"></a> `_Kernel.kernel`：`1`。 [test_ptx_umma_masked.py 第 152 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L152)

<a id="args-5f3d3d0e929961"></a> `_Kernel.kernel`：`2 * M_DIM * K_DIM`。 [test_ptx_umma_masked.py 第 127 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L127)

<a id="args-465a627a9a6867"></a> `_Kernel.kernel`：`K * N`。 [test_ptx_umma_masked.py 第 132 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L132)

<a id="args-31e1e081f2216d"></a> `_Kernel.kernel`：`M_DIM * K_DIM`。 [test_ptx_umma_masked.py 第 129 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L129)

<a id="args-1aac34ca085ca2"></a> `_SmemRoundTrip.kernel`：`_SMEM_BLOCK_ELEMS`。 [test_complex.py 第 138 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L138)

<a id="args-32829ea5379fd5"></a> `_WsSsF16Kernel.kernel`：`1`。 [test_ptx_umma_ws.py 第 325 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L325)

<a id="args-7c30cfbb8b5fa3"></a> `_WsSsF16Kernel.kernel`：`K * N`。 [test_ptx_umma_ws.py 第 302 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L302)

<a id="args-a81a12e83263cd"></a> `_WsSsF16Kernel.kernel`：`M * K`。 [test_ptx_umma_ws.py 第 301 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L301)

<a id="args-4926174c7a6ca9"></a> `_WsSsTf32CollectorKernel.kernel`：`1`。 [test_ptx_umma_ws.py 第 474 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L474)

<a id="args-3a10ab194226ed"></a> `_WsSsTf32CollectorKernel.kernel`：`K * N`。 [test_ptx_umma_ws.py 第 458 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L458)

<a id="args-8b83cb48e4de6f"></a> `_WsSsTf32CollectorKernel.kernel`：`M * K`。 [test_ptx_umma_ws.py 第 457 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L457)

<a id="args-622f8349204435"></a> `_WsSsTf32Kernel.kernel`：`1`。 [test_ptx_umma_ws.py 第 169 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L169)

<a id="args-4992d946fce360"></a> `_WsSsTf32Kernel.kernel`：`K * N`。 [test_ptx_umma_ws.py 第 146 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L146)

<a id="args-0391c051ebbcd5"></a> `_WsSsTf32Kernel.kernel`：`M * K`。 [test_ptx_umma_ws.py 第 145 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L145)

<a id="args-c1362da3aa0caa"></a> `_as_bshkrd_tensor`：`(1, tensor.shape[0], h_k, h_r, tensor.shape[2])`，`stride=(0, tensor.stride[0], tensor.stride[1] * h_r, tensor.stride[1], tensor.stride[2])`。 [sm100_hd256_2cta_fmha_backward.py 第 55 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L55)

<a id="args-496fec558ef773"></a> `_as_bshkrd_tensor`：`(tensor.shape[0], tensor.shape[1], h_k, h_r, tensor.shape[3])`，`stride=(tensor.stride[0], tensor.stride[1], tensor.stride[2] * h_r, tensor.stride[2], tensor.stride[3])`。 [sm100_hd256_2cta_fmha_backward.py 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L40)

<a id="args-59cd97d58e6d61"></a> `_as_shhb_tensor`：`(tensor.shape[1], ((h_r, h_k), b))`，`stride=(tensor.stride[1], ((tensor.stride[0], tensor.stride[0] * h_r), 0))`。 [sm100_hd256_2cta_fmha_backward.py 第 91 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L91)

<a id="args-f08fce138b5f6f"></a> `_as_shhb_tensor`：`(tensor.shape[2], ((h_r, h_k), tensor.shape[0]))`，`stride=(tensor.stride[2], ((tensor.stride[1], tensor.stride[1] * h_r), tensor.stride[0]))`。 [sm100_hd256_2cta_fmha_backward.py 第 79 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L79)

<a id="args-1601a8bab5355a"></a> `_convert_layout_acc_mn`：`acc_layout.shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L140)

<a id="args-90c468159a329a"></a> `_convert_layout_acc_mn`：`shape`，`stride=stride`。 [dense_blockscaled_gemm_sm120_b12x.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L162)

<a id="args-168483ab9d4efb"></a> `_create_jit_functions.run_large_batch`：`(TILE_K, TILE_V, NUM_STAGES)`，`stride=(TILE_V_PADDED, 1, TILE_K * TILE_V_PADDED)`。 [kda_decode.py 第 1417 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1417)

<a id="args-92c0589970c0ed"></a> `_create_jit_functions.run_large_batch_varlen`：`(TILE_K, TILE_V, NUM_STAGES)`，`stride=(TILE_V_PADDED, 1, TILE_K * TILE_V_PADDED)`。 [kda_decode.py 第 1486 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1486)

<a id="args-cfd8b1fce823ca"></a> `_create_jit_functions.run_small_batch`：`(TILE_K, TILE_V_SMALL, NUM_STAGES)`，`stride=(TILE_V_SMALL_PADDED, 1, TILE_K * TILE_V_SMALL_PADDED)`。 [kda_decode.py 第 1274 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1274)

<a id="args-5e8fa82a5294ab"></a> `_create_jit_functions.run_small_batch_varlen`：`(TILE_K, TILE_V_SMALL, NUM_STAGES)`，`stride=(TILE_V_SMALL_PADDED, 1, TILE_K * TILE_V_SMALL_PADDED)`。 [kda_decode.py 第 1346 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1346)

<a id="args-57f9db5b13191e"></a> `_define_kernels.kda_kernel_large_batch`：`(TILE_K,)`，`stride=(1,)`。 [kda_decode.py 第 845 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L845)

<a id="args-6989fc4416b538"></a> `_define_kernels.kda_kernel_large_batch`：`(TILE_V,)`，`stride=(1,)`。 [kda_decode.py 第 843 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L843)

<a id="args-3a1ec1a40c684e"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`(TILE_K,)`，`stride=(1,)`。 [kda_decode.py 第 1060 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1060)

<a id="args-9f721b27d9999f"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`(TILE_V,)`，`stride=(1,)`。 [kda_decode.py 第 1058 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1058)

<a id="args-942dd864fd0cf3"></a> `_define_kernels.kda_kernel_small_batch`：`(TILE_K,)`，`stride=(1,)`。 [kda_decode.py 第 370 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L370)

<a id="args-7c0ddbe7501328"></a> `_define_kernels.kda_kernel_small_batch`：`(TILE_V_SMALL,)`，`stride=(1,)`。 [kda_decode.py 第 368 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L368)

<a id="args-1eb68dd53fe73c"></a> `_define_kernels.kda_kernel_small_batch_varlen`：`(TILE_K,)`，`stride=(1,)`。 [kda_decode.py 第 611 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L611)

<a id="args-a9d8d87fd03381"></a> `_define_kernels.kda_kernel_small_batch_varlen`：`(TILE_V_SMALL,)`，`stride=(1,)`。 [kda_decode.py 第 609 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L609)

<a id="args-c02d755b1663ad"></a> `_get_lane_warp_layouts`：`(cute.arch.WARP_SIZE, num_warps, 1)`，`stride=(0, 1, 0)`。 [epi_ops.py 第 126 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L126)

<a id="args-28b9e6d616cd2d"></a> `_get_lane_warp_layouts`：`(cute.arch.WARP_SIZE, num_warps, 1)`，`stride=(1, 0, 0)`。 [epi_ops.py 第 118 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L118)

<a id="args-8e36769c530160"></a> `_get_lane_warp_layouts`：`(tile_M_size, tile_N_size)`。 [epi_ops.py 第 112 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L112)

<a id="args-e7c54fe6ca9643"></a> `_sm100_dense_tma_cta_v_map`：`((atom_l, atom_k), rest_l, rest_k)`，`stride=((cute.E(0), cute.E(1)), leading_panel_stride, atom_k * cute.E(1))`。 [tma.py 第 171 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L171)

<a id="args-4288655d56218f"></a> `_sm100_dense_tma_cta_v_map_from_shape`：`((atom_rows, k_inst), rest_rows, cols // k_inst)`，`stride=((cute.E(0), cute.E(1)), leading_panel_stride, k_inst * cute.E(1))`。 [tma.py 第 199 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L199)

<a id="args-40ab87cffc5a6e"></a> `_sm100_dense_tma_flat_cta_v_map`：`((atom_rows, rest_rows), cols)`，`stride=((cute.E(0), leading_panel_stride), cute.E(1))`。 [tma.py 第 225 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L225)

<a id="args-4f5a0c87c51c4e"></a> `alias_acc_as_tmem`：`((16, 4), cols, stage)`，`stride=((dp_stride, 32 * dp_stride), 1, stage_stride)`。 [tmem.py 第 236 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L236)

<a id="args-a49420b45aea97"></a> `alias_acc_as_tmem`：`cute.append(shape, stage)`，`stride=(dp_stride, 1, stage_stride)`。 [tmem.py 第 241 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L241)

<a id="args-9efff8410aea88"></a> `assume_stride_divisibility`：`tensor.shape`，`stride=new_stride`。 [epi_utils.py 第 24 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_utils.py#L24)

<a id="args-51d545f3b727b2"></a> `assume_tensor_aligned`：`t.shape`，`stride=assume_strides_aligned(t)`。 [cute_dsl_utils.py 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_utils.py#L59)

<a id="args-6dcbe4c719b716"></a> `build_fmha_launch_params`：`cluster_shape_mnk`。 [collective_builder.py 第 88 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L88)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
