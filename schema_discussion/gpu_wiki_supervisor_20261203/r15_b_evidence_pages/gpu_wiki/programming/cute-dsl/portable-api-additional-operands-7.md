# PORTABLE · 算法实参和分发对象（7）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-a12b051ad542133"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[2], (res[i + 4], res[i + 5])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L450)

<a id="operand-f8a126742c45a1e"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[3], (res[i + 6], res[i + 7])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L451)

<a id="operand-6e4ac6346a01093"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[0], local_sum[1]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L452)

<a id="operand-dfec769f39401e4"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[2], local_sum[3]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L453)

<a id="operand-4d84fa9f81e8951"></a> `fadd_reduce`。对两个 FP32 lane 分别加法。实参 `local_sum[0], local_sum[2]`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L454)

<a id="operand-dddd5edc87095a3"></a> `gather_k_get_tma_copy_fn`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1453)

<a id="operand-53ac640f288390c"></a> `gather_m_get_tma_copy_fn`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1404)

<a id="operand-66a995b8ba175d9"></a> `geglu`。对两个 FP32 lane 分别乘法。实参 `gelu_tanh_approx(x), y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L721)

<a id="operand-72fe2cec3ae5212"></a> `gelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `x, x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L158)

<a id="operand-6963f911b988282"></a> `gelu_tanh_approx`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `x_sq, (sqrt_2_over_pi_coeff, sqrt_2_over_pi_coeff), (sqrt_2_over_pi, sqrt_2_over_pi)`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L159)

<a id="operand-7b6d96ddfa3358e"></a> `gelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `x, x_sq_scaled`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L162)

<a id="operand-72f8806a91bfbbf"></a> `gelu_tanh_approx`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `tanh_z, x, x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L164)

<a id="operand-e70f03feab54a0d"></a> `gelu_tanh_approx`。对两个 FP32 lane 分别乘法。实参 `(0.5, 0.5), x_tanh_z`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L165)

<a id="operand-3e5862c075fe306"></a> `get_copy_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L47)

<a id="operand-d94b84d3d655c01"></a> `get_copy_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L217)

<a id="operand-4cd7b67455cb3b0"></a> `get_cute_packed_mask_aux_vec._mod`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `b_str, divby=4`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L669)

<a id="operand-a2484ba8ae5093e"></a> `get_cute_packed_mask_aux_vec._mod`。向编译器声明输入满足此约束，调用端应保证谓词真实成立。实参 `m_str, divby=4`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L670)

<a id="operand-178e5a200cc7d35"></a> `get_max_tmem_alloc_cols`。查询该接口用于 TMEM 分配的最大列数。实参 `compute_capability`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/compat.py#L39)

<a id="operand-d410de072707143"></a> `get_raster_order_from_option`。向上对齐到给定粒度后再分配或切块。实参 `problem_shape_ncluster_mn[0], group_size`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L46)

<a id="operand-acb924fa49f975b"></a> `get_raster_order_from_option`。向上对齐到给定粒度后再分配或切块。实参 `problem_shape_ncluster_mn[1], group_size`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L47)

<a id="operand-ff04da6604ffc99"></a> `get_smem_layout_atom`。组合外/内布局及偏移形成新的坐标映射。实参 `cute.make_swizzle(swizzle_bits, swizzle_base, swizzle_base), 0, cute.make_ordered_layout((8 if cutlass.const_expr(k_dim % 32 == 0) else 16, smem_k_block_size), order=(1, 0))`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L25)

<a id="operand-d65be516419aaa3"></a> `get_smem_layout_atom`。组合外/内布局及偏移形成新的坐标映射。实参 `cute.make_swizzle(swizzle_bits, swizzle_base, swizzle_base), 0, cute.make_ordered_layout((8 if cutlass.const_expr(k_dim % 32 == 0) else 16, smem_k_block_size), order=(1, 0))`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/ampere_helpers.py#L29)

<a id="operand-af2930cb350cac2"></a> `get_smem_load_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L509)

<a id="operand-bf4e75fa9efb1fb"></a> `get_smem_store_C.copy_fn`。在共享内存的普通视图与 async proxy 间建立该形式规定的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L554)

<a id="operand-724b089b51fdd05"></a> `get_smem_store_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L224)

<a id="operand-6ea109ea41085ad"></a> `get_smem_store_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L307)

<a id="operand-9c7c0c881b8817b"></a> `get_smem_store_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L485)

<a id="operand-70041f276e70552"></a> `get_smem_store_atom`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L249)

<a id="operand-3ddf74231015c9f"></a> `glu`。对两个 FP32 lane 分别乘法。实参 `sigmoid_x, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L630)

<a id="operand-12df1d00534a4a0"></a> `handle_block_sparse_empty_tile_correction_sm100`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val * LOG2_E - row_max_value * softmax_scale_log2, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L711)

<a id="operand-dc56f33250f25f6"></a> `handle_block_sparse_empty_tile_correction_sm100`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `sink_val * LOG2_E - row_max_value * softmax_scale_log2 + max_offset, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L811)

<a id="operand-b33d885ce076788"></a> `main`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out_fa4_bf16, out_ref_bf16, atol=args.atol_bf16, rtol=args.rtol_bf16`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L324)

<a id="operand-9a5c3b2c4980f9a"></a> `main`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out_fa4_fp8, ref_baseline, atol=args.atol_fp8, rtol=args.rtol_fp8`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L396)

<a id="operand-d3b70e734ff4d5b"></a> `make_cotiled_copy`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.make_layout(atom_layout_tv.shape[1], stride=atom_layout_tv.stride[1], loc=loc, ip=ip), loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L881)

<a id="operand-d45fd2f1580358f"></a> `make_cotiled_copy`。在兼容的形状与 stride 上合并相邻 mode。实参 `cute.composition(data_layout, cute.make_layout(layout_tv_data.shape[1], stride=layout_tv_data.stride[1], loc=loc, ip=ip), loc=loc, ip=ip), loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L886)

<a id="operand-ada20977bb4abba"></a> `make_fake_tensor`。为编译或测试构造张量描述。实参 `dtype, shape, stride=stride, assumed_align=divisibility * dtype.width // 8`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/compile_utils.py#L17)

<a id="operand-006770b0f4cab8e"></a> `make_smem_layout`。在兼容的形状与 stride 上合并相邻 mode。实参 `smem_layout_staged, target_profile=(1, 1, 1) if const_expr(num_stages is not None) else (1, 1), loc=loc, ip=ip`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L155)

<a id="operand-357e7d3dc74e6ae"></a> `make_smem_layout_kmajor`。组合外/内布局及偏移形成新的坐标映射。实参 `atom.inner, 0, cute.make_layout(((atom_rows, k_inst), rest_rows, cols // k_inst, stages), stride=((cols, 1), atom_rows * cols if rest_rows > 1 else 0, k_inst, rows * cols))`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L37)

<a id="operand-8272cc92e41ab7d"></a> `online_softmax_reduce`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `x * log2_e - max_x * log2_e, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L207)

<a id="operand-725339a46ef7d9e"></a> `online_softmax_reduce`。计算自然指数。实参 `max_x_single_warp - max_x_final, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L237)

<a id="operand-978ff18e5913eb7"></a> `online_softmax_reduce`。计算自然指数。实参 `max_x - max_x_final, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L240)

<a id="operand-3b2640c758f8b64"></a> `online_softmax_reduce`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L243)

<a id="operand-0a3cb77888b1222"></a> `online_softmax_reduce`。计算自然指数。实参 `max_x_single_warp[i] - max_x_final, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L278)

<a id="operand-80cea71a29e128c"></a> `online_softmax_reduce`。计算自然指数。实参 `max_x - max_x_final, fastmath=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L283)

<a id="operand-216c6dd3656caab"></a> `packed_row_sum`。对两个 FP32 lane 分别加法。实参 `row_sum_vec, (scores[i], scores[i + 1])`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax_math.py#L37)

<a id="operand-2115a76c312152d"></a> `permute_Cregs_b32_for_ldsm`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `right0, offset=right_idx, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L152)

<a id="operand-08903655b062fa6"></a> `permute_Cregs_b32_for_ldsm`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `left0, offset=left_idx, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L154)

<a id="operand-2327bd1ae5812f8"></a> `permute_Cregs_b32_for_stsm`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `left0, offset=left_idx, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L107)

<a id="operand-268d9648f4c0102"></a> `permute_Cregs_b32_for_stsm`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `right0, offset=right_idx, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L109)

<a id="operand-8ea73f54103e62b"></a> `permute_gated_Cregs_b16`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `upper0, offset=upper_idx, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L67)

<a id="operand-ca41bf79434431a"></a> `permute_gated_Cregs_b16`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `lower0, offset=lower_idx, mask_and_clamp=mask_and_clamp`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L68)

<a id="operand-71056662959db89"></a> `predicate_k`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tAcA[(0, rest_v), 0, rest_k][1], limit`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L416)

<a id="operand-459b6ff5f282171"></a> `predicate_k`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tAcA[(0, rest_v), 0, rest_k][1], limit`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L497)

<a id="operand-da5e49c003c432e"></a> `predicate_k`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tXcX[(0, rest_v), 0, rest_k][1], limit`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1310)

<a id="operand-b0b9596da6d4c8e"></a> `predicate_k`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tAcA[(0, rest_v), 0, rest_k][1], limit`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L279)

<a id="operand-6b83c39f92a277a"></a> `predicate_k`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tAcA[(0, rest_v), 0, rest_k][1], limit`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L387)

<a id="operand-2d754fd49e7c299"></a> `reglu`。对两个 FP32 lane 分别乘法。实参 `relu_x, y`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L677)

<a id="operand-decd8d15d21bd93"></a> `relu_sq`。对两个 FP32 lane 分别乘法。实参 `relu_x, x`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/activation.py#L116)

<a id="operand-3116ac6998dcfcc"></a> `rowvec_reduce_accumulate`。将两个 FP32 lane 各自做一次 fused multiply-add。实参 `val, scale, acc`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L789)

<a id="operand-d41144135d95887"></a> `rowvec_reduce_accumulate`。对两个 FP32 lane 分别加法。实参 `val, acc`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L793)

<a id="operand-a77f0c723f7f933"></a> `run`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o_ref, o_torch.to(torch_ref_dtype), atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2241)

<a id="operand-7218205a505aaf6"></a> `run`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o_ref, o_torch.to(torch_ref_dtype), atol=tolerance, rtol=1e-05`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2298)

<a id="operand-91831b7173ede83"></a> `run_quack_trace.sample_quack_trace_kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `acc`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L144)

<a id="operand-553bca695de2c26"></a> `run_sgemm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `_c, torch.matmul(_a, _b), atol=0.001, rtol=0.001`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L212)

<a id="operand-e6b10313ab492de"></a> `run_sgemm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `_c, torch.matmul(_a, _b), atol=0.001, rtol=0.001`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L300)

<a id="operand-466f87d543f9668"></a> `run_sgemm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `_c, torch.matmul(_a, _b), atol=0.01, rtol=0.01`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/sgemm.py#L82)

<a id="operand-3c38c3eafcda750"></a> `s2t_get_copy_fn`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `cta_group`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1045)

<a id="operand-b75caee735d1e2a"></a> `sample_trace_kernel`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `acc`。 [源中调用或条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/examples.py#L50)

<a id="operand-e60ab3b236cbe9f"></a> `scalar_scale_score`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `score, cutlass.Float32(aux_scalars[0])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L121)

<a id="operand-a6db77c68d759a0"></a> `scalar_scale_score_bwd`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `grad, cutlass.Float32(aux_scalars[0])`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L126)

<a id="operand-6c908cf4c060dad"></a> `score_mod_alibi`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `h_idx, -8`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L90)

<a id="operand-7dde8c25f0f247d"></a> `score_mod_alibi`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `slope_exp.to(cutlass.Float32) * cute.full_like(score, 0.125 * 0.6931471805599453 * 1.4426950408889634)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L91)

<a id="operand-00dadf51f50c05a"></a> `score_mod_alibi`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `score, 0.125 * 0.6931471805599453 * 1.4426950408889634`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L93)

<a id="operand-ec2e0cdc18b2329"></a> `score_mod_alibi`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `h_idx, -8`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L90)

<a id="operand-3febe8a65267954"></a> `score_mod_alibi`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `slope_exp.to(cutlass.Float32) * cute.full_like(score, 0.125 * 0.6931471805599453 * 1.4426950408889634)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L91)

<a id="operand-e848e624ef88f1d"></a> `score_mod_alibi`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `score, 0.125 * 0.6931471805599453 * 1.4426950408889634`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L93)

<a id="operand-fa8d9b022bf944a"></a> `score_mod_alibi_vectorized`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `h_idx, -8`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L102)

<a id="operand-ee758b488c25548"></a> `score_mod_alibi_vectorized`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `slope_exp.to(cutlass.Float32) * cute.full_like(score, 0.125 * 0.6931471805599453 * 1.4426950408889634)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L103)

<a id="operand-96b95257418cf07"></a> `score_mod_alibi_vectorized`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `score, 0.125 * 0.6931471805599453 * 1.4426950408889634`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L105)

<a id="operand-96f51966d745d21"></a> `score_mod_alibi_vectorized`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `h_idx, -8`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L102)

<a id="operand-80bf1da92755ea1"></a> `score_mod_alibi_vectorized`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `slope_exp.to(cutlass.Float32) * cute.full_like(score, 0.125 * 0.6931471805599453 * 1.4426950408889634)`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L103)

<a id="operand-05348b6765682d5"></a> `score_mod_alibi_vectorized`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `score, 0.125 * 0.6931471805599453 * 1.4426950408889634`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L105)

<a id="operand-9eb33396d1aabb3"></a> `score_mod_block_diagonal`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L128)

<a id="operand-52cd0a590df4c7c"></a> `score_mod_block_diagonal`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L128)

<a id="operand-cbc7f618e88234f"></a> `score_mod_bwd_5`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `grad, 2.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L743)

<a id="operand-8493eb9cf9500a7"></a> `score_mod_bwd_5`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `grad, 2.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L696)

<a id="operand-cac2f0cc6055cff"></a> `score_mod_bwd_squared`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `grad, 2.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L776)

<a id="operand-028872731e5f6aa"></a> `score_mod_bwd_squared`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `grad, 2.0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L729)

<a id="operand-23eda2508ba733d"></a> `score_mod_causal`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L26)

<a id="operand-7bc379d221e2d31"></a> `score_mod_causal`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L26)

<a id="operand-e64bd672e8e9cdc"></a> `score_mod_causal_v2`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `diff, 0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L134)

<a id="operand-2d5528b96a7e388"></a> `score_mod_causal_v2`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L135)

<a id="operand-4c6db8b581034d0"></a> `score_mod_causal_v2`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `diff, 0`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L134)

<a id="operand-cf10d36dff25efb"></a> `score_mod_causal_v2`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L135)

<a id="operand-b88fd8785048139"></a> `score_mod_causal_vectorized`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L37)

<a id="operand-e77b4b55c091417"></a> `score_mod_causal_vectorized`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L37)

<a id="operand-1e1414c6f39cddc"></a> `score_mod_debug_global_idx`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, 0.001`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L481)

<a id="operand-ea1e07099286572"></a> `score_mod_debug_global_idx`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, 0.001`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L481)

<a id="operand-a152da2b84bc82d"></a> `score_mod_global_logical_rel_plus_kv_bias`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, 0.01`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L301)

<a id="operand-dd2f8f11674cdf3"></a> `score_mod_global_logical_rel_plus_kv_bias`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, 0.01`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L301)

<a id="operand-da1bda42a8e2cc7"></a> `score_mod_global_rel_plus_kv_bias`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, 0.1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L249)

<a id="operand-44f6d7c220d6855"></a> `score_mod_global_rel_plus_kv_bias`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, 0.1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L249)

<a id="operand-08262839f6dc102"></a> `score_mod_rel_bias_x2`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `abs_diff, 2`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L63)

<a id="operand-0049bef7ee0d8ac"></a> `score_mod_rel_bias_x2`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `abs_diff, 2`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L63)

<a id="operand-764ae8800b99efe"></a> `score_mod_sliding_window`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `abs_diff, 256`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L119)

<a id="operand-56088723588454c"></a> `score_mod_sliding_window`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L120)

<a id="operand-c67ac78755b4745"></a> `score_mod_sliding_window`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `abs_diff, 256`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L119)

<a id="operand-d4aff7438f0dccc"></a> `score_mod_sliding_window`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, float('-inf')`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L120)

<a id="operand-b029916c6778a65"></a> `score_mod_stress_complex_arithmetic`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `tSrS_ssa, 0.001`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L326)

<a id="operand-f1af6f0633f5f78"></a> `score_mod_stress_complex_arithmetic`。按参照 tensor 的形状和表示构造给定填充值的对象。实参 `b_idx, 1`。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L334)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-48e870b2a)
