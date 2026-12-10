# cute.make_copy_atom · 调用时的参数与作用域（6）

把拷贝操作与元素表示绑定成 copy atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-01aa29a7c784ac"></a> `_FullyFusedDeltaRuleSm120.qk_store`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [delta_rule_sm120.py 第 348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L348)

<a id="args-db13cb810aee72"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.inverse_dtype`。 [delta_rule_sm90.py 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L254)

<a id="args-91718a7b549e6f"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.inverse_dtype`。 [delta_rule_sm90.py 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L237)

<a id="args-b1cab1cd31d7fe"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [delta_rule_sm90.py 第 784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L784)

<a id="args-00e0e315d029d5"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`warp.StMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [delta_rule_sm90.py 第 810 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L810)

<a id="args-b196ff6aeb3d46"></a> `_FullyFusedDeltaRuleSm90.kv_load`：`cute.nvgpu.CopyUniversalOp()`，`gKV.element_type`。 [delta_rule_sm90.py 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L618)

<a id="args-13343f58ab36f4"></a> `_FullyFusedDeltaRuleSm90.kv_store`：`cute.nvgpu.CopyUniversalOp()`，`gKV.element_type`。 [delta_rule_sm90.py 第 634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L634)

<a id="args-dde840999422c1"></a> `_FullyFusedDeltaRuleSm90.qk_store`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [delta_rule_sm90.py 第 337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L337)

<a id="args-342706d3d7d25a"></a> `_Kernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`Float32`。 [test_ptx_umma_masked.py 第 227 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L227)

<a id="args-0e546568a9df92"></a> `_Kernel.kernel`：`tcgen05.Ld16x256bOp(Repetition(8), Pack.NONE)`，`Float32`。 [test_ptx_umma_masked.py 第 212 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L212)

<a id="args-5ccb10fd39ce7c"></a> `cpasync_bulk_get_copy_fn.copy_bulk`：`cpasync.CopyBulkG2SOp()`，`src.element_type`。 [copy_utils.py 第 959 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L959)

<a id="args-77d93dace76fb8"></a> `cpasync_bulk_get_copy_fn.copy_bulk_single_stage`：`cpasync.CopyBulkG2SOp()`，`src.element_type`。 [copy_utils.py 第 972 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L972)

<a id="args-acb65c931ad6e5"></a> `dKGemmKernel.__call__`：`cute.nvgpu.CopyUniversalOp()`，`self.c_dtype`，`num_bits_per_copy=vector_width_dK`。 [flash_bwd_mla_dk_sm100.py 第 315 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L315)

<a id="args-143c008cc12652"></a> `dKGemmKernel.__call__`：`cute.nvgpu.cpasync.CopyG2SOp()`，`self.idx_dtype`，`num_bits_per_copy=32`。 [flash_bwd_mla_dk_sm100.py 第 326 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L326)

<a id="args-b52fb5eb3a479b"></a> `epilog_smem_copy_atom`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float16`，`num_bits_per_copy=(2 if not transpose else 1) * cutlass.Float16.width`。 [copy_utils.py 第 590 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L590)

<a id="args-65d7cd1740e7ec"></a> `epilog_smem_copy_atom`：`warp.StMatrix8x8x16bOp(transpose, num_matrices=4 if epi_tile[1] % 16 == 0 else 2)`，`cutlass.Float16`。 [copy_utils.py 第 596 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L596)

<a id="args-24e8f2e3d37e7f"></a> `gather_k_get_tma_copy_fn`：`cute.nvgpu.CopyUniversalOp()`，`Int32`，`num_bits_per_copy=128`。 [copy_utils.py 第 1453 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1453)

<a id="args-d9f56931180750"></a> `gather_m_get_tma_copy_fn`：`cute.nvgpu.CopyUniversalOp()`，`Int32`，`num_bits_per_copy=128`。 [copy_utils.py 第 1404 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1404)

<a id="args-93740966b13ac4"></a> `get_copy_atom`：`copy_op`，`dtype`，`num_bits_per_copy=num_copy_bits`。 [copy_utils.py 第 218 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L218)

<a id="args-400e7973a9b094"></a> `get_smem_load_atom`：`cute.nvgpu.CopyUniversalOp()`，`element_type`，`num_bits_per_copy=(2 if not transpose else 1) * element_type.width`。 [copy_utils.py 第 508 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L508)

<a id="args-28a26855d8139e"></a> `get_smem_load_atom`：`warp.LdMatrix8x8x16bOp(transpose=transpose, num_matrices=num_matrices)`，`element_type`。 [copy_utils.py 第 519 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L519)

<a id="args-40df32a44e79ec"></a> `get_smem_store_atom`：`cute.nvgpu.CopyUniversalOp()`，`element_type`，`num_bits_per_copy=(2 if not transpose else 1) * element_type.width`。 [copy_utils.py 第 484 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L484)

<a id="args-6cc6d8d66f5456"></a> `get_smem_store_atom`：`cute.nvgpu.CopyUniversalOp()`，`element_type`，`num_bits_per_copy=2 * element_type.width`。 [utils.py 第 306 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L306)

<a id="args-8870e98e1d951c"></a> `get_smem_store_atom`：`cute.nvgpu.warp.StMatrix8x8x16bOp(transpose=transpose, num_matrices=4)`，`element_type`。 [utils.py 第 312 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L312)

<a id="args-4874ec08959c6d"></a> `get_smem_store_atom`：`warp.StMatrix8x8x16bOp(transpose=transpose, num_matrices=num_matrices)`，`element_type`。 [copy_utils.py 第 495 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L495)

<a id="args-323869e9d4253f"></a> `get_smem_store_op`：`CopyUniversalOp()`，`elem_ty_d`，`loc=loc`，`ip=ip`。 [__init__.py 第 96 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/__init__.py#L96)

<a id="args-d8a2b99d0ece9f"></a> `get_smem_store_op`：`op`，`elem_ty_d`，`loc=loc`，`ip=ip`。 [__init__.py 第 231 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/__init__.py#L231)

<a id="args-3da84e461f34cb"></a> `kernel`：`cpasync.CopyBulkG2SOp()`，`Float32`。 [racecheck_repro_1d_bulk.py 第 44 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L44)

<a id="args-17f1c74de3f7a6"></a> `kernel`：`cute.nvgpu.CopyUniversalOp()`，`io_dtype`。 [dense_gemm_4.py 第 393 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L393)

<a id="args-9f075619bfef8b"></a> `kernel`：`tcgen05.Ld32x32bOp(tcgen05.Repetition.x64)`，`cutlass.Float32`。 [dense_gemm_2.py 第 225 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L225)

<a id="args-5321c08202ad4f"></a> `load_h_chunk_async`：`cute.nvgpu.cpasync.CopyG2SOp(cache_mode=cute.nvgpu.cpasync.LoadCacheMode.GLOBAL)`，`cutlass.BFloat16`，`num_bits_per_copy=copy_bits`。 [recurrent_kda.py 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L152)

<a id="args-ec0ed00d860a7c"></a> `load_qkvg_async`：`cute.nvgpu.cpasync.CopyG2SOp(cache_mode=cute.nvgpu.cpasync.LoadCacheMode.GLOBAL)`，`cutlass.BFloat16`，`num_bits_per_copy=copy_bits`。 [recurrent_kda.py 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L226)

<a id="args-53b703ecbbc178"></a> `load_tensor_as_a`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`src_dtype`。 [helpers.py 第 191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L191)

<a id="args-c359ac45f50d58"></a> `load_tensor_as_a`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`src_dtype`。 [helpers.py 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L195)

<a id="args-2eba72c6a2270c"></a> `load_tensor_as_c`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`src_dtype`。 [helpers.py 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L157)

<a id="args-9684ba416d7781"></a> `load_tensor_as_c`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`src_dtype`。 [helpers.py 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L161)

<a id="args-9f1967ba1397e1"></a> `run_gdn_decode_kernel_big_batch_nontranspose`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=128`。 [gdn_decode_nontranspose.py 第 625 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L625)

<a id="args-b95d93c1be22ff"></a> `run_gdn_decode_kernel_big_batch_pretranspose`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=128`。 [gdn_decode_pretranspose.py 第 823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L823)

<a id="args-3b7c3a94d36fdc"></a> `run_gdn_decode_kernel_small_batch_nontranspose`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=128`。 [gdn_decode_nontranspose.py 第 545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L545)

<a id="args-9f3d2731dde74f"></a> `run_gdn_decode_kernel_small_batch_pretranspose`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=128`。 [gdn_decode_pretranspose.py 第 716 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L716)

<a id="args-391910e0069b34"></a> `run_la_decode_kernel_big_batch_pretranspose`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=128`。 [la_decode.py 第 430 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L430)

<a id="args-c704674af7e6df"></a> `run_la_decode_kernel_small_batch_pretranspose`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=128`。 [la_decode.py 第 514 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L514)

<a id="args-8c934a3538f224"></a> `s2r_partition_from_t2r`：`warp.LdMatrix8x8x16bOp(transpose=transpose, num_matrices=4)`，`dtype`。 [copy_utils.py 第 1169 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1169)

<a id="args-9d5d03c1b1d6da"></a> `s2t_get_copy_fn`：`tcgen05.Cp4x32x128bOp(cta_group)`，`dst_tensor.element_type`。 [copy_utils.py 第 1045 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1045)

<a id="args-828113fb0be895"></a> `sgemm_host`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float32`，`num_bits_per_copy=a.element_type.width`。 [mma_atom.py 第 137 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L137)

<a id="args-f601c035197af8"></a> `sgemm_host`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float32`，`num_bits_per_copy=b.element_type.width`。 [mma_atom.py 第 145 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L145)

<a id="args-bccdc02551e027"></a> `sgemm_host`：`cute.nvgpu.cpasync.CopyG2SOp()`，`cutlass.Float32`，`num_bits_per_copy=a.element_type.width`。 [pipelining.py 第 208 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L208)

<a id="args-bbcaaa89e51e09"></a> `sgemm_host`：`cute.nvgpu.cpasync.CopyG2SOp()`，`cutlass.Float32`，`num_bits_per_copy=b.element_type.width`。 [pipelining.py 第 217 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L217)

<a id="args-af88dfef7fb404"></a> `sgemm_kernel`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float32`。 [mma_atom.py 第 107 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L107)

<a id="args-3e58e22487375f"></a> `sm100_4x4x1_kernel_builder.kernel`：`cute.nvgpu.CopyUniversalOp()`，`d_dtype`。 [dense_gemm_2sm.py 第 447 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L447)

<a id="args-0832c144298f04"></a> `sm90_get_smem_load_op`：`cute.nvgpu.CopyUniversalOp()`，`elem_ty_c`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 474 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L474)

<a id="args-f03d0a2f1699c0"></a> `sm90_get_smem_load_op`：`warp.LdMatrix8x8x16bOp(is_m_major, 4)`，`elem_ty_c`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 472 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L472)

<a id="args-e2a58b69adc21f"></a> `store_h_smem_to_gmem`：`CopyUniversalOp()`，`cutlass.BFloat16`，`num_bits_per_copy=copy_bits`。 [recurrent_kda.py 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L96)

<a id="args-ffcbfd7ad5d0be"></a> `test_tmem_store_shapes`：`tcgen05.St32x32bOp(tcgen05.Repetition.x2)`，`cutlass.Float32`。 [minimal_tmem_shape.py 第 34 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L34)

<a id="args-dc57744db9ff72"></a> `tiled_copy_1d`：`copy_op`，`dtype`，`num_bits_per_copy=num_copy_bits`。 [copy_utils.py 第 242 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L242)

<a id="args-8403ff7d8adfaf"></a> `tiled_copy_2d`：`copy_op`，`dtype`，`num_bits_per_copy=num_copy_bits`。 [copy_utils.py 第 257 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L257)

<a id="args-1a54d735c6941c"></a> `tmem_store_atom_from_load_atom`：`store_op`，`dst_dtype`。 [copy_utils.py 第 98 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L98)

[返回cute.make_copy_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
