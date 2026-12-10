# cute.make_copy_atom · 调用时的参数与作用域（4）

把拷贝操作与元素表示绑定成 copy atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b867330265a57f"></a> `GroupedQueryAttentionDecode.decode`：`tmem_store_op_l`，`acc_dtype`。 [gqa_decode.py 第 1206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1206)

<a id="args-16c10bfcbaca54"></a> `GroupedQueryAttentionDecode.decode`：`tmem_store_op_o`，`acc_dtype`。 [gqa_decode.py 第 1374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1374)

<a id="args-b61a33bf01953c"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`cute.nvgpu.cpasync.CopyDsmemStoreOp()`，`acc_dtype`，`num_bits_per_copy=copy_vec_bits`。 [gqa_decode.py 第 1709 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1709)

<a id="args-207fc8aa5e98fa"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`cute.nvgpu.CopyUniversalOp()`，`Float32`。 [gqa_decode.py 第 1916 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1916)

<a id="args-4d4867f5126862"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`Float32`，`num_bits_per_copy=32`。 [gqa_decode.py 第 1912 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1912)

<a id="args-8a689ecff286df"></a> `GroupedQueryAttentionDecodePaged.decode`：`cute.nvgpu.cpasync.CopyG2SOp()`，`Int32`，`num_bits_per_copy=32`。 [gqa_decode_paged.py 第 640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L640)

<a id="args-27630b87b794bd"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_op_l`，`acc_dtype`。 [gqa_decode_paged.py 第 1401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1401)

<a id="args-977680f1aeea77"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_op_o`，`acc_dtype`。 [gqa_decode_paged.py 第 1605 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1605)

<a id="args-0412062e31ee00"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_op_s`，`acc_dtype`。 [gqa_decode_paged.py 第 1384 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1384)

<a id="args-1cf977ce4f2731"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_store_op_l`，`acc_dtype`。 [gqa_decode_paged.py 第 1402 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1402)

<a id="args-0399f779c4a451"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_store_op_o`，`acc_dtype`。 [gqa_decode_paged.py 第 1606 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1606)

<a id="args-193ba039c0c480"></a> `HadamardTransform.__call__`：`cute.nvgpu.CopyUniversalOp()`，`plan.dtype`，`num_bits_per_copy=plan.copy_vecsize * plan.dtype.width`。 [hadamard.py 第 653 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L653)

<a id="args-d1d10c5c1afee4"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=2)`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5155 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5155)

<a id="args-f58b41562e63d9"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=2)`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5159 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5159)

<a id="args-4892de700b9661"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=False, num_matrices=2)`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5163 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5163)

<a id="args-f82cd14cd614c4"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5291 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5291)

<a id="args-8444c10f532b83"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5295 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5295)

<a id="args-26969a61cace28"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5299 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5299)

<a id="args-12fd7e6bd4a71f"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`copy_op_r2s`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5022 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5022)

<a id="args-9ff7855dfc7bf1"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`copy_op_s2r`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5020 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5020)

<a id="args-852ab76447799e"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`copy_op_s2r_t`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5021 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5021)

<a id="args-9913be5c3d0e21"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [kda_fully_fused_sm100_wip.py 第 4601 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4601)

<a id="args-540a8dd80b31ed"></a> `KDAChunkwise.epilog_tmem_load_and_partition_acc`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [kda_fully_fused_sm100_wip.py 第 4549 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4549)

<a id="args-0a3a3a319d8ebd"></a> `KDAChunkwise.kernel`：`copy_op_A_s2r`，`self.q_dtype`。 [kda_fully_fused_sm100_wip.py 第 3378 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3378)

<a id="args-92386ecae2b1f4"></a> `KDAChunkwise.kernel`：`copy_op_B_s2r`，`self.k_dtype`。 [kda_fully_fused_sm100_wip.py 第 3379 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3379)

<a id="args-8a5ca636f13592"></a> `KDAChunkwise.kernel`：`copy_op_epi_r2s`，`self.inverse_dtype`。 [kda_fully_fused_sm100_wip.py 第 3419 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3419)

<a id="args-5ee18f229b77b7"></a> `KDAChunkwise.kernel`：`copy_op_epi_r2s`，`self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 3416 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3416)

<a id="args-9474e9de8c7346"></a> `KDAChunkwise.kernel`：`copy_op_epi_s2r`，`self.inverse_dtype`。 [kda_fully_fused_sm100_wip.py 第 3413 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3413)

<a id="args-d806a438601ca1"></a> `KDAChunkwise.kernel`：`copy_op_epi_s2r`，`self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 3411 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3411)

<a id="args-d56c368a4a3305"></a> `KDAChunkwise.kernel`：`copy_op_qk_r2s`，`self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 2277 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2277)

<a id="args-14903233c326c8"></a> `KDAChunkwise.kernel`：`copy_op_qk_s2r`，`self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 2274 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2274)

<a id="args-369c954d3fdeb7"></a> `KDAChunkwise.kernel`：`copy_op_r2s`，`self.inverse_dtype`。 [kda_fully_fused_sm100_wip.py 第 3382 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3382)

<a id="args-804e0be3275099"></a> `KDAChunkwise.kernel`：`copy_op_r2s`，`self.q_dtype`。 [kda_fully_fused_sm100_wip.py 第 3380 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3380)

<a id="args-146054bc8fe9d3"></a> `KDAChunkwise.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.g_dtype`，`num_bits_per_copy=64`。 [kda_fully_fused_sm100_wip.py 第 2270 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2270)

<a id="args-34b6b869fcdc1f"></a> `KDAChunkwise.load_row_mat8x8`：`cute.nvgpu.CopyUniversalOp()`，`mat.element_type`，`num_bits_per_copy=mat.element_type.width * 8`。 [kda_fully_fused_sm100_wip.py 第 4951 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4951)

<a id="args-9a4aebd41d474d"></a> `KDAChunkwise.make_s2r_partitions_prologue`：`cute.nvgpu.CopyUniversalOp()`，`dtype`，`num_bits_per_copy=dtype.width`。 [kda_fully_fused_sm100_wip.py 第 5807 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5807)

<a id="args-952df53fcd0545"></a> `KDAChunkwise.make_s2r_partitions_v`：`cute.nvgpu.CopyUniversalOp()`，`dtype`，`num_bits_per_copy=dtype.width * 1`。 [kda_fully_fused_sm100_wip.py 第 5762 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5762)

<a id="args-7bbd75789b6565"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`cute.nvgpu.CopyUniversalOp()`，`sM.element_type`，`num_bits_per_copy=num_bits_per_copy`。 [kda_fully_fused_sm100_wip.py 第 4819 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4819)

<a id="args-7f98f9fa324591"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`cute.nvgpu.CopyUniversalOp()`，`sM_f16.element_type`，`num_bits_per_copy=num_bits_per_copy`。 [kda_fully_fused_sm100_wip.py 第 4813 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4813)

<a id="args-12f2b8df75096b"></a> `KDAChunkwise.store_row_mat8x8`：`cute.nvgpu.CopyUniversalOp()`，`mat.element_type`，`num_bits_per_copy=mat.element_type.width * 8`。 [kda_fully_fused_sm100_wip.py 第 4973 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4973)

<a id="args-ae5b3e837f39f6"></a> `KDAChunkwise.tmem_load_and_partition_kk`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [kda_fully_fused_sm100_wip.py 第 4382 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4382)

<a id="args-d466b4f2e743de"></a> `KDAChunkwise.tmem_load_and_partition_qk`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [kda_fully_fused_sm100_wip.py 第 4413 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4413)

<a id="args-58e8c481e97a80"></a> `KDAChunkwise.tmem_load_partition_kv`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [kda_fully_fused_sm100_wip.py 第 4324 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4324)

<a id="args-303ce30c91316a"></a> `KDAChunkwise.tmem_store_and_partition_acc`：`tcgen05.St32x32bOp(tcgen05.Repetition(32), tcgen05.Unpack.NONE)`，`dtype`。 [kda_fully_fused_sm100_wip.py 第 4355 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4355)

<a id="args-d89d916e280c1e"></a> `LayerNormKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mX.element_type`，`num_bits_per_copy=copy_bits`。 [layernorm.py 第 168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L168)

<a id="args-55bc83b89d16b1"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [linear_attn_sm100.py 第 1793 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1793)

<a id="args-4e728f8596fb5d"></a> `LinearAttentionChunkwise.epilog_tmem_load_and_partition_acc`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [linear_attn_sm100.py 第 1741 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1741)

<a id="args-e5eeb1c7ed820c"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [linear_attn_sm100.py 第 1638 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1638)

<a id="args-377e01f8c8c8c6"></a> `LinearAttentionChunkwise.tmem_store_and_partition_acc`：`tcgen05.St32x32bOp(tcgen05.Repetition(32), tcgen05.Unpack.NONE)`，`dtype`。 [linear_attn_sm100.py 第 1611 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1611)

<a id="args-cad3dcd9bc3825"></a> `LinearAttentionChunkwise.tmem_store_and_partition_kv`：`tcgen05.St32x32bOp(tcgen05.Repetition(8), tcgen05.Unpack.UNPACK_32b_IN_16b)`，`dtype`。 [linear_attn_sm100.py 第 1587 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1587)

<a id="args-46e270f48afd9f"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [lightning_attn_sm100.py 第 2483 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2483)

<a id="args-b3c0b219a39a9b"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_load_and_partition_acc`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [lightning_attn_sm100.py 第 2432 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2432)

<a id="args-f88a5c3ba2c295"></a> `LinearAttentionChunkwiseDecay.kernel`：`copy_op_k_r2s`，`self.io_dtype`。 [lightning_attn_sm100.py 第 1168 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1168)

<a id="args-848e865b8b40d3"></a> `LinearAttentionChunkwiseDecay.kernel`：`copy_op_k_s2r`，`self.io_dtype`。 [lightning_attn_sm100.py 第 1164 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1164)

<a id="args-ddea016cf75b3d"></a> `LinearAttentionChunkwiseDecay.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.io_dtype`，`num_bits_per_copy=universal_copy_bits`。 [lightning_attn_sm100.py 第 2001 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2001)

<a id="args-3f746590d165f9"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [lightning_attn_sm100.py 第 2343 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2343)

<a id="args-4ed909423bafd8"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc`：`tcgen05.St32x32bOp(tcgen05.Repetition(32), tcgen05.Unpack.NONE)`，`dtype`。 [lightning_attn_sm100.py 第 2316 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2316)

<a id="args-b915d0edd02201"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_kv`：`tcgen05.St32x32bOp(tcgen05.Repetition(8), tcgen05.Unpack.UNPACK_32b_IN_16b)`，`dtype`。 [lightning_attn_sm100.py 第 2294 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2294)

<a id="args-d0531a1c7ddfd8"></a> `MLAComputeRole.exchange_p_cor_metadata`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_compute.py 第 147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L147)

<a id="args-061f75e890efae"></a> `MLAComputeRole.softmax`：`cute.nvgpu.CopyUniversalOp()`，`self.q_dtype`，`num_bits_per_copy=universal_copy_bits`。 [mla_compute.py 第 408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L408)

<a id="args-ac1e8f5a6fedb5"></a> `MLAComputeRole.softmax`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_compute.py 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L230)

<a id="args-33f5eb2afe398c"></a> `MLAComputeRole.softmax`：`tcgen05.copy.LdRed32x32bOp(tcgen05.copy.Repetition(64), redOp=tcgen05.TmemLoadRedOp.MAX)`，`self.acc_dtype`。 [mla_compute.py 第 273 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L273)

<a id="args-45905bad7ea33a"></a> `MLACorrectionRole._rescale_one_iter`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_correction.py 第 291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L291)

<a id="args-5a25c3f04cdc88"></a> `MLACorrectionRole._tmem_load_partition`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_correction.py 第 149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L149)

<a id="args-7512eb4f55f01c"></a> `MLACorrectionRole.get_correction_factor`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_correction.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L247)

[返回cute.make_copy_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
