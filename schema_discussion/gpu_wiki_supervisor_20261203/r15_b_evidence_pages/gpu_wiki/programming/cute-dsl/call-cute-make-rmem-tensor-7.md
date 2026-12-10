# cute.make_rmem_tensor · 调用时的参数与作用域（7）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-148bda4d822889"></a> `gdn_verify_kernel_mtp_inline`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_mtp.py 第 1727 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1727)

<a id="args-f9b42bf3c6cbac"></a> `gdn_verify_kernel_mtp_inline`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_mtp.py 第 1716 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1716)

<a id="args-855021247b25ff"></a> `gdn_wide_vec_kernel`：`cute.make_layout((ILP_ROWS, vec), stride=(vec, 1))`，`cutlass.Float32`。 [gdn_decode_bf16_state.py 第 970 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L970)

<a id="args-4d4247c7047e5c"></a> `gdn_wide_vec_kernel`：`cute.make_layout((ILP_ROWS,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_bf16_state.py 第 999 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L999)

<a id="args-5634343a80cd01"></a> `gdn_wide_vec_kernel`：`cute.make_layout((vec,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_bf16_state.py 第 975 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L975)

<a id="args-bbb0d43aef5fcf"></a> `gdn_wide_vec_kernel`：`cute.make_layout((vec,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_bf16_state.py 第 973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L973)

<a id="args-d196dc14d2066b"></a> `gdn_wide_vec_kernel_t1`：`cute.make_layout((ILP_ROWS, vec), stride=(vec, 1))`，`cutlass.Float32`。 [gdn_decode_bf16_state.py 第 2012 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2012)

<a id="args-0999918448a487"></a> `gdn_wide_vec_kernel_t1`：`cute.make_layout((vec,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_bf16_state.py 第 2017 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2017)

<a id="args-923d15736a5f32"></a> `gdn_wide_vec_kernel_t1`：`cute.make_layout((vec,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_bf16_state.py 第 2015 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2015)

<a id="args-a3da4bf7206e66"></a> `gemm_zero_init`：`tiled_mma.partition_shape_C(shape)`，`Float32`。 [sm90_utils.py 第 139 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L139)

<a id="args-b353900ac00aa7"></a> `get_cute_packed_mask_aux_vec._mod`：`1`，`dtype=cutlass.Uint32`。 [mask_mod_definitions.py 第 647 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L647)

<a id="args-6e250f9536573d"></a> `get_cute_packed_mask_aux_vec._mod`：`num_words`，`dtype=cutlass.Uint32`。 [mask_mod_definitions.py 第 681 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L681)

<a id="args-d9dab3a24bf373"></a> `get_cute_sliding_window_mask_vec._cute_sliding_window_mask_vec`：`1`，`dtype=cutlass.Uint32`。 [mask_mod_definitions.py 第 549 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L549)

<a id="args-90770f56ee87ec"></a> `get_smem_store_epi`：`tRS_rC_shape`，`tiled_mma.op.acc_dtype`。 [copy_utils.py 第 626 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L626)

<a id="args-8313c2916c4a4e"></a> `half2_max_abs_8`：`(8,)`，`Uint32`。 [fp4_common.py 第 1371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1371)

<a id="args-7468ea796edd82"></a> `half2_mul_8`：`(8,)`，`Uint32`。 [fp4_common.py 第 1352 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1352)

<a id="args-e3af3680828501"></a> `half2_to_float16`：`(16,)`，`Float32`。 [fp4_common.py 第 1406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1406)

<a id="args-239e9aec1e899f"></a> `kernel`：`tDgC[None, None, 0].shape`，`acc_dtype`。 [dense_gemm_2.py 第 238 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L238)

<a id="args-0f8605ddde6ff6"></a> `kernel`：`tDgC[None, None, 0].shape`，`io_dtype`。 [dense_gemm_2.py 第 240 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L240)

<a id="args-0a4de2731b64a5"></a> `kernel`：`tDgC[None, None, None, 0, 0, 0, 0].shape`，`acc_dtype`。 [dense_gemm_7.py 第 433 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L433)

<a id="args-872cb25337fd66"></a> `kernel`：`tDgC[None, None, None, 0, 0, 0, 0].shape`，`io_dtype`。 [dense_gemm_7.py 第 436 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L436)

<a id="args-51dccf0dccbc12"></a> `kernel`：`tDgC[None, None, None, 0, 0].shape`，`acc_dtype`。 [dense_gemm_4.py 第 312 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L312)

<a id="args-cc367f61734525"></a> `kernel`：`tDgC[None, None, None, 0, 0].shape`，`io_dtype`。 [dense_gemm_4.py 第 314 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L314)

<a id="args-0f2f3993dc4031"></a> `kernel`：`tTR_gC[None, None, None, 0, 0, 0, 0].shape`，`acc_dtype`。 [dense_gemm_7.py 第 383 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L383)

<a id="args-38d05f8a312655"></a> `kernel`：`tTR_gC[None, None, None, 0, 0, 0, 0].shape`，`io_dtype`。 [dense_gemm_7.py 第 386 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L386)

<a id="args-b3212c8ecfce0d"></a> `kernel`：`tTR_gC[None, None, None, 0, 0].shape`，`acc_dtype`。 [dense_gemm_5.py 第 333 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L333)

<a id="args-f3101003f0b955"></a> `kernel`：`tTR_gC[None, None, None, 0, 0].shape`，`io_dtype`。 [dense_gemm_5.py 第 336 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L336)

<a id="args-da702ba83918ec"></a> `kernel`：`tTRgC[None, None, None, 0, 0, 0, 0, 0, 0].shape`，`acc_dtype`。 [dense_gemm_1.py 第 313 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L313)

<a id="args-a906ebb6ad4773"></a> `kernel`：`tTRgC[None, None, None, 0, 0, 0, 0, 0, 0].shape`，`io_dtype`。 [dense_gemm_1.py 第 317 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L317)

<a id="args-17d94813d2e72b"></a> `la_decode_kernel_big_batch_pretranspose`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.Float32`。 [la_decode.py 第 285 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L285)

<a id="args-2f99c849e65d75"></a> `la_decode_kernel_small_batch_pretranspose`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.Float32`。 [la_decode.py 第 120 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L120)

<a id="args-7d5ea5d80f9942"></a> `load_8_half2`：`(8,)`，`Uint32`。 [fp4_common.py 第 1331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1331)

<a id="args-9117d07e710096"></a> `load_f32_16_from_smem`：`(16,)`，`Float32`。 [fp4_common.py 第 1445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1445)

<a id="args-ddb23375f42cb4"></a> `load_s2r_retile`：`dst_shape`，`src.element_type`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 187 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L187)

<a id="args-e37e7dfafbf8ba"></a> `load_scale_from_smem`：`num_rows`，`Float32`。 [softmax.py 第 230 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L230)

<a id="args-34bf834498faeb"></a> `load_tensor_as_a`：`tiled_mma.partition_shape_A(a_shape)`，`src_dtype`。 [helpers.py 第 200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L200)

<a id="args-4d757aa337bf3a"></a> `load_tensor_as_c`：`tiled_mma.partition_shape_C(c_shape)`，`src_dtype`。 [helpers.py 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L166)

<a id="args-e19249b3fd2484"></a> `normalize_and_store_qk_to_smem`：`(HEAD_DIM // 32,)`，`cutlass.Float32`。 [recurrent_kda.py 第 469 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L469)

<a id="args-91372794b7d84e"></a> `online_softmax_reduce`：`num_iter`，`Float32`。 [reduce.py 第 262 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L262)

<a id="args-b260dca065a64e"></a> `partition_fragment_ABC`：`thr_mma.partition_shape_C((shape_mnk[1], shape_mnk[0]))`，`Float32`。 [sm80_utils.py 第 20 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm80_utils.py#L20)

<a id="args-8e421e6cd80d09"></a> `partition_fragment_ABC`：`thr_mma.partition_shape_C(shape_mnk[:2])`，`Float32`。 [sm80_utils.py 第 14 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm80_utils.py#L14)

<a id="args-7cf57e84706835"></a> `predicate_k`：`cute.make_layout((cute.size(tAcA, mode=[0, 1]), cute.size(tAcA, mode=[1]), cute.size(tAcA, mode=[2])), stride=(cute.size(tAcA, mode=[2]), 0, 1))`，`Boolean`。 [copy_utils.py 第 270 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L270)

<a id="args-48945aad22ebf9"></a> `predicate_k`：`cute.make_layout((cute.size(tAcA, mode=[0, 1]), cute.size(tAcA, mode=[1]), cute.size(tAcA, mode=[2])), stride=(cute.size(tAcA, mode=[2]), 0, 1))`，`cutlass.Boolean`。 [utils.py 第 488 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L488)

<a id="args-fc8f713a6a7a31"></a> `predicate_k`：`cute.make_layout((cute.size(tXcX, mode=[0, 1]), cute.size(tXcX, mode=[1]), cute.size(tXcX, mode=[2])), stride=(cute.size(tXcX, mode=[2]), 0, 1))`，`cutlass.Boolean`。 [utils.py 第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L589)

<a id="args-d2267439619e57"></a> `predicate_k_3d`：`cute.make_layout((cute.size(tXcX, mode=[0, 1]), cute.size(tXcX, mode=[1]), cute.size(tXcX, mode=[2])), stride=(cute.size(tXcX, mode=[2]), 0, 1))`，`cutlass.Boolean`。 [utils.py 第 614 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L614)

<a id="args-3d04eaf402b522"></a> `quantize_and_pack_16`：`(16,)`，`Float32`。 [fp4_common.py 第 1425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1425)

<a id="args-cb42a510484f54"></a> `quantize_and_pack_16_fast`：`(16,)`，`Float32`。 [fp4_common.py 第 2370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L2370)

<a id="args-46df8d5fe9dafc"></a> `r2s_partition_from_t2r`：`frag_shape`，`dtype`。 [copy_utils.py 第 1139 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1139)

<a id="args-bb505b20c92854"></a> `recurrent_kda_decode_kernel`：`(32,)`，`cutlass.Float32`。 [recurrent_kda.py 第 724 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L724)

<a id="args-bcdfb9b14e4cc1"></a> `recurrent_kda_decode_vtile_kernel`：`(32,)`，`cutlass.Float32`。 [recurrent_kda.py 第 1240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1240)

<a id="args-355e10c099efba"></a> `relu2_16`：`(16,)`，`Float32`。 [fp4_common.py 第 2479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L2479)

<a id="args-19002c8c3066b2"></a> `s2r_partition_from_t2r`：`r_layout`，`dtype`。 [copy_utils.py 第 1178 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1178)

<a id="args-53b06377e10a8c"></a> `scalar_to_ssa`：`1`，`dtype`。 [utils.py 第 933 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L933)

<a id="args-551490f8bc87fa"></a> `score_mod_alibi_vectorized`：`kv_idx.shape`，`diff0.dtype`。 [score_mod_definitions.py 第 108 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L108)

<a id="args-a7376eacbebde2"></a> `score_mod_batch_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L142)

<a id="args-248d4a7e1641b2"></a> `score_mod_batch_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 144 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L144)

<a id="args-61f4c1e6ca4934"></a> `score_mod_batch_bias_vectorized`：`1`，`dtype`。 [score_mod_definitions.py 第 154 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L154)

<a id="args-efe52eb535e17f"></a> `score_mod_causal_vectorized`：`kv_idx.shape`，`dtype=cutlass.Boolean`。 [score_mod_definitions.py 第 31 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L31)

<a id="args-be6d7ec01c5479"></a> `score_mod_dual_buffer`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 166 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L166)

<a id="args-671b8ecc897ca7"></a> `score_mod_dual_buffer`：`1`，`dtype`。 [score_mod_definitions.py 第 168 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L168)

<a id="args-77a78b59361e59"></a> `score_mod_dual_buffer_vectorized`：`1`，`dtype`。 [score_mod_definitions.py 第 186 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L186)

<a id="args-1ae082df570d15"></a> `score_mod_global_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 213 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L213)

<a id="args-18dd4e7e34af3f"></a> `score_mod_global_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 215 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L215)

<a id="args-63a136073cf51d"></a> `score_mod_global_logical_rel_plus_kv_bias`：`1`，`cutlass.Int32`。 [score_mod_definitions.py 第 303 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L303)

<a id="args-33369a45b0a277"></a> `score_mod_global_logical_rel_plus_kv_bias`：`1`，`dtype`。 [score_mod_definitions.py 第 305 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L305)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
