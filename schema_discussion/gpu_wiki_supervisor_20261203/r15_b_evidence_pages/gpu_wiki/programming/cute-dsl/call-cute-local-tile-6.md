# cute.local_tile · 调用时的参数与作用域（6）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8c243d0b6ba2ad"></a> `GroupedQueryAttentionDecodePaged.decode`：原 tensor为 `tBsP_nm`，tile为 `tBsP_nk_tile`，tile 坐标为 `(0, 0, None, None)`。 [gqa_decode_paged.py 第 848 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L848)

<a id="args-efc5dfa2ca77b2"></a> `HadamardTransform.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(None, 0)`。 [hadamard.py 第 697 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L697)

<a id="args-fae2f2b9626e76"></a> `KDAChunkwise.local_tile_partition_for_mma_operand`：原 tensor为 `tensor_x`，tile为 `cute.slice_(tile_shape, coord)`，tile 坐标为 `(None, None, (hidx, bidx)) if not no_cta_coord else (None, None, None)`。 [kda_fully_fused_sm100_wip.py 第 5526 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5526)

<a id="args-aba9469ff646f5"></a> `LayerNormKernel.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, 0)`。 [layernorm.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L165)

<a id="args-c0884fce4537d8"></a> `LayerNormKernel.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, 0)`。 [layernorm.py 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L164)

<a id="args-f6063658b4771c"></a> `LayerNormKernel.kernel`：原 tensor为 `mY`，tile为 `tiler_mn`，tile 坐标为 `(bidx, 0)`。 [layernorm.py 第 163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L163)

<a id="args-d438cd4aeb0446"></a> `LinearAttentionChunkwise.local_tile_partition_for_mma_operand`：原 tensor为 `tensor_x`，tile为 `cute.slice_(tile_shape, coord)`，tile 坐标为 `(None, None, (hidx, bidx)) if not no_cta_coord else (None, None, None)`。 [linear_attn_sm100.py 第 1986 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1986)

<a id="args-bb538715ead4b1"></a> `LinearAttentionChunkwiseDecay.local_tile_partition_for_mma_operand`：原 tensor为 `tensor_x`，tile为 `cute.slice_(tile_shape, coord)`，tile 坐标为 `(None, None, hidx) if cutlass.const_expr(self.is_varlen) and (not no_cta_coord) else (None, None, (hidx, bidx)) if not no_cta_coord else (None, None, None)`。 [lightning_attn_sm100.py 第 2740 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2740)

<a id="args-1d78d657484e44"></a> `MLACorrectionRole._epilogue_one_iter`：原 tensor为 `cute.make_identity_tensor(epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None].shape)`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_correction.py 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L429)

<a id="args-a121384e279098"></a> `MLACorrectionRole._epilogue_one_iter`：原 tensor为 `cute.make_identity_tensor(epilogue_params.mLSE.shape)`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_correction.py 第 408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L408)

<a id="args-17cce13e76f45a"></a> `MLACorrectionRole._epilogue_one_iter`：原 tensor为 `epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None]`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_correction.py 第 419 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L419)

<a id="args-7eaa09987b172d"></a> `MLACorrectionRole._epilogue_one_iter`：原 tensor为 `epilogue_params.mLSE`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_correction.py 第 398 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L398)

<a id="args-effb410db7336d"></a> `MLACorrectionRole._tmem_load_partition`：原 tensor为 `common_params.mAccO[None, common_params.blk_coord[3], None, None, None]`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_correction.py 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L166)

<a id="args-e77def5b2eed7c"></a> `MLACorrectionRole._tmem_load_partition`：原 tensor为 `common_params.mO`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_correction.py 第 191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L191)

<a id="args-2b3decd57774ab"></a> `MLACorrectionRole._tmem_load_partition`：原 tensor为 `cute.make_identity_tensor(common_params.mAccO[None, common_params.blk_coord[3], None, None, None].shape)`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_correction.py 第 176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L176)

<a id="args-dc497a87bf4593"></a> `MLACorrectionRole._tmem_load_partition`：原 tensor为 `cute.make_identity_tensor(common_params.mO.shape)`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_correction.py 第 201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L201)

<a id="args-b0d6e17f591a20"></a> `MoEDynamicKernel.kernel`：原 tensor为 `mA`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [moe_dynamic_kernel.py 第 1510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1510)

<a id="args-9eb1e2e9ec5310"></a> `MoEDynamicKernel.kernel`：原 tensor为 `mB_down`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_dynamic_kernel.py 第 1590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1590)

<a id="args-083bbeee5acaf3"></a> `MoEDynamicKernel.kernel`：原 tensor为 `mB_w13`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_dynamic_kernel.py 第 1518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1518)

<a id="args-2f19604c07deba"></a> `MoEDynamicKernel.kernel`：原 tensor为 `mSFA`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [moe_dynamic_kernel.py 第 1523 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1523)

<a id="args-06d55672abcb03"></a> `MoEDynamicKernel.kernel`：原 tensor为 `mSFB_down`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_dynamic_kernel.py 第 1595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1595)

<a id="args-0b96cc60f27b7e"></a> `MoEDynamicKernel.kernel`：原 tensor为 `mSFB_w13`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_dynamic_kernel.py 第 1526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1526)

<a id="args-9ef3c15cea8ed3"></a> `MoEMicroKernel.kernel`：原 tensor为 `mA`，tile为 `self.sa_tile_shape_mk`，tile 坐标为 `(None, None, None)`。 [moe_micro_kernel.py 第 1164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1164)

<a id="args-ed5b00700c5be6"></a> `MoEMicroKernel.kernel`：原 tensor为 `mB_down`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_micro_kernel.py 第 1237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1237)

<a id="args-3285aaa3eae4c8"></a> `MoEMicroKernel.kernel`：原 tensor为 `mB_w13`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_micro_kernel.py 第 1169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1169)

<a id="args-f35d1eab59fe5e"></a> `MoEMicroKernel.kernel`：原 tensor为 `mSFA`，tile为 `self.sfa_tile_shape_mk`，tile 坐标为 `(None, None, None)`。 [moe_micro_kernel.py 第 1174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1174)

<a id="args-376c832695bca2"></a> `MoEMicroKernel.kernel`：原 tensor为 `mSFB_down`，tile为 `self.sfb_tile_shape_nk`，tile 坐标为 `(None, None, None)`。 [moe_micro_kernel.py 第 1242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1242)

<a id="args-51f1d3949f3d0a"></a> `MoEMicroKernel.kernel`：原 tensor为 `mSFB_w13`，tile为 `self.sfb_tile_shape_nk`，tile 坐标为 `(None, None, None)`。 [moe_micro_kernel.py 第 1175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1175)

<a id="args-cc77305541fdd9"></a> `MoEMicroKernel.kernel`：原 tensor为 `sA`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(sa_tile_offset, 0, None)`。 [moe_micro_kernel.py 第 1438 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1438)

<a id="args-fb87ce6e5800d5"></a> `MoEMicroKernel.kernel`：原 tensor为 `sSFA`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(sfa_tile_offset, 0, None)`。 [moe_micro_kernel.py 第 1455 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1455)

<a id="args-398e45ae56d94d"></a> `MoEMicroKernel.kernel`：原 tensor为 `sSFB`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(output_tile_idx % self.sfb_tiles_per_block, 0, None)`。 [moe_micro_kernel.py 第 2009 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2009)

<a id="args-c0cb8fce469d87"></a> `MoEMicroKernel.kernel`：原 tensor为 `sSFB`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(sfb_tile_offset, 0, None)`。 [moe_micro_kernel.py 第 1474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1474)

<a id="args-d87591ec619a9b"></a> `MoEMicroKernel.kernel`：原 tensor为 `sSFB_up`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(sfb_tile_offset, 0, None)`。 [moe_micro_kernel.py 第 1479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1479)

<a id="args-47d586b65e9088"></a> `MoEStaticKernel.kernel`：原 tensor为 `mA`，tile为 `self.sa_tile_shape_mk`，tile 坐标为 `(None, None, None)`。 [moe_static_kernel.py 第 1113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1113)

<a id="args-d40e875d2bf78b"></a> `MoEStaticKernel.kernel`：原 tensor为 `mB_down`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_static_kernel.py 第 1186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1186)

<a id="args-a00bcec7eb2795"></a> `MoEStaticKernel.kernel`：原 tensor为 `mB_w13`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [moe_static_kernel.py 第 1118 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1118)

<a id="args-bdea253edf8e1f"></a> `MoEStaticKernel.kernel`：原 tensor为 `mSFA`，tile为 `self.sfa_tile_shape_mk`，tile 坐标为 `(None, None, None)`。 [moe_static_kernel.py 第 1123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1123)

<a id="args-c7c264688c4d37"></a> `MoEStaticKernel.kernel`：原 tensor为 `mSFB_down`，tile为 `self.sfb_tile_shape_nk`，tile 坐标为 `(None, None, None)`。 [moe_static_kernel.py 第 1191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1191)

<a id="args-9a04d8c9ad744f"></a> `MoEStaticKernel.kernel`：原 tensor为 `mSFB_w13`，tile为 `self.sfb_tile_shape_nk`，tile 坐标为 `(None, None, None)`。 [moe_static_kernel.py 第 1124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1124)

<a id="args-e40b7ce2285160"></a> `MoEStaticKernel.kernel`：原 tensor为 `sA`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(sa_tile_offset, 0, None)`。 [moe_static_kernel.py 第 1370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1370)

<a id="args-b3fcc4bf7ec7c0"></a> `MoEStaticKernel.kernel`：原 tensor为 `sSFA`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(sfa_tile_offset, 0, None)`。 [moe_static_kernel.py 第 1387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1387)

<a id="args-1c69a2a725082e"></a> `MoEStaticKernel.kernel`：原 tensor为 `sSFB`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(output_tile_idx % self.sfb_tiles_per_block, 0, None)`。 [moe_static_kernel.py 第 1926 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1926)

<a id="args-cb8666f09134bb"></a> `MoEStaticKernel.kernel`：原 tensor为 `sSFB`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(sfb_tile_offset, 0, None)`。 [moe_static_kernel.py 第 1406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1406)

<a id="args-424ea4c1ac66a9"></a> `MoEStaticKernel.kernel`：原 tensor为 `sSFB_up`，tile为 `cute.slice_(self.tile_shape_mnk, (0, None, None))`，tile 坐标为 `(sfb_tile_offset, 0, None)`。 [moe_static_kernel.py 第 1411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1411)

<a id="args-93739cd25bdbd5"></a> `NVFP4QuantizeTMAKernel.kernel`：原 tensor为 `gInput_tma`，tile为 `(_TMA_ROW_TILE, _TMA_NUM_CONSUMER_WARPS, _TMA_COL_TILE)`，tile 坐标为 `(None, None, None)`。 [nvfp4_quantize.py 第 1130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1130)

<a id="args-d695cae6053547"></a> `PersistentDenseGemmKernel.kernel`：原 tensor为 `c_mc`，tile为 `cute.slice_(self.mma_tiler, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [gemm_allreduce_two_shot.py 第 1445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1445)

<a id="args-b1e136103d6952"></a> `PersistentDenseGemmKernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(self.mma_tiler, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_gemm_persistent.py 第 694 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L694)

<a id="args-e2b1181f752e7b"></a> `PersistentDenseGemmKernel.kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_(self.mma_tiler, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_gemm_persistent.py 第 698 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L698)

<a id="args-def440257f4b74"></a> `PersistentDenseGemmKernel.kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(self.mma_tiler, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [dense_gemm_persistent.py 第 702 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L702)

<a id="args-a35b8f8c7cba99"></a> `QKRMSNormKernel.kernel`：原 tensor为 `mX`，tile为 `(1, 1, self.cols_per_tile)`，tile 坐标为 `(batch_idx, head_idx, 0)`。 [rmsnorm.py 第 566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L566)

<a id="args-9f19dbb01e65dc"></a> `QKRMSNormKernel.kernel`：原 tensor为 `mY`，tile为 `(1, 1, self.cols_per_tile)`，tile 坐标为 `(batch_idx, head_idx, 0)`。 [rmsnorm.py 第 571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L571)

<a id="args-325b18f2361fa9"></a> `QKRMSNormKernel.kernel`：原 tensor为 `sX`，tile为 `tiler_1d`，tile 坐标为 `(row_in_block, 0)`。 [rmsnorm.py 第 612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L612)

<a id="args-c9761fe88ff110"></a> `RMSNorm.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [rmsnorm.py 第 192 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L192)

<a id="args-f234eb90f17de7"></a> `RMSNorm.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm.py 第 188 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L188)

<a id="args-6a1d51de036807"></a> `RMSNormBackward.kernel`：原 tensor为 `mT`，tile为 `(1, tiler_mn[1])`，tile 坐标为 `(bidx_start, cluster_y)`。 [rmsnorm.py 第 759 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L759)

<a id="args-de8f431a4b9e50"></a> `RMSNormBackward.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(None, cluster_y)`。 [rmsnorm.py 第 754 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L754)

<a id="args-84da6984ce716e"></a> `RMSNormBackward.kernel`：原 tensor为 `mW`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [rmsnorm.py 第 757 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L757)

<a id="args-d4162b6bb6f189"></a> `RMSNormBackward.kernel`：原 tensor为 `mX_tma`，tile为 `tiler_mn`，tile 坐标为 `(None, cluster_y)`。 [rmsnorm.py 第 848 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L848)

<a id="args-4ac8db97ece5d4"></a> `RMSNormBackward.kernel`：原 tensor为 `mdO_tma`，tile为 `tiler_mn`，tile 坐标为 `(None, cluster_y)`。 [rmsnorm.py 第 849 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L849)

<a id="args-19c654c428e701"></a> `RMSNormFP4QuantKernel.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm_fp4quant.py 第 401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L401)

<a id="args-6fa0edd2660464"></a> `RMSNormFP4QuantKernel.kernel`：原 tensor为 `mW_2d`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [rmsnorm_fp4quant.py 第 408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L408)

<a id="args-6d66d7931f5932"></a> `RMSNormFP4QuantKernel.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm_fp4quant.py 第 400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L400)

<a id="args-5af71fb72cf045"></a> `RMSNormKernel.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm.py 第 304 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L304)

<a id="args-3b7ee29a6e61f6"></a> `RMSNormKernel.kernel`：原 tensor为 `mW_2d`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [rmsnorm.py 第 310 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L310)

<a id="args-7757844188064c"></a> `RMSNormKernel.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm.py 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L302)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
