# cute.make_tensor · 调用时的参数与作用域（13）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-60a1908613985a"></a> `copy_torch_fp4_tensor_kernel`：`a_ptr`，`layout=cute.make_ordered_layout((3, 8), order=(1, 0))`。 [test_fp4_tensor_torch_cute.py 第 12 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_tensor_torch_cute.py#L12)

<a id="args-0b0fd9a57f5459"></a> `copy_torch_fp4_tensor_kernel`：`b_ptr`，`layout=cute.make_ordered_layout((3, 8), order=(1, 0))`。 [test_fp4_tensor_torch_cute.py 第 13 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_tensor_torch_cute.py#L13)

<a id="args-98da97c3b9bf2c"></a> `create_ragged_tensor_for_tma`：`T.iterator`，`cute.make_layout(new_shape, stride=new_stride)`。 [copy_utils.py 第 372 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L372)

<a id="args-ece8628df3d0d5"></a> `create_ragged_tensor_for_tma`：`new_ptr`，`cute.make_layout(new_shape, stride=new_stride)`。 [copy_utils.py 第 359 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L359)

<a id="args-03e0c3aadbd65b"></a> `dKGemmKernel.__call__`：`I.iterator`，`cute.select(I.layout, [1, 0])`。 [flash_bwd_mla_dk_sm100.py 第 162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L162)

<a id="args-e2ee63af4a29c8"></a> `dKGemmKernel.__call__`：`Q.iterator`，`cute.select(Q.layout, [2, 1, 0])`。 [flash_bwd_mla_dk_sm100.py 第 163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L163)

<a id="args-485961f26c12a1"></a> `dKGemmKernel.__call__`：`dKaccum.iterator`，`cute.select(dKaccum.layout, [1, 0])`。 [flash_bwd_mla_dk_sm100.py 第 164 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L164)

<a id="args-c3ef4c60243f45"></a> `dKGemmKernel.__call__`：`dS.iterator`，`cute.select(dS.layout, [2, 1, 0])`。 [flash_bwd_mla_dk_sm100.py 第 161 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L161)

<a id="args-c44ce59596d1e3"></a> `dKGemmKernel.epilogue_scatter_reduce`：`sC.iterator`，`cute.select(sC.layout, [1, 0, 2])`。 [flash_bwd_mla_dk_sm100.py 第 1051 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1051)

<a id="args-9fa05fac915230"></a> `dKGemmKernel.kernel`：`tmem_ptr`，`tCtdK_fake.layout`。 [flash_bwd_mla_dk_sm100.py 第 789 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L789)

<a id="args-53ef2137eed806"></a> `dQdQvGemmKernel.__call__.group_batch_seqlen`：`t.iterator`，`cute.make_layout((t.shape[1], t.shape[0], *t.shape[2:]), stride=(t.stride[1], t.stride[0], *t.stride[2:]))`。 [flash_bwd_mla_dq_dqv_sm100.py 第 161 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L161)

<a id="args-e293643451d913"></a> `dQdQvGemmKernel.__call__.static_reshape`：`t.iterator`，`cute.make_layout((*static_shapes, t.shape[0]), stride=(*(t.stride[i] for i in static_modes), t.stride[0]))`。 [flash_bwd_mla_dq_dqv_sm100.py 第 182 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L182)

<a id="args-1e3f6382b67f6f"></a> `dQdQvGemmKernel.kernel`：`cute.recast_ptr(sK.iterator, sdQ_layout.inner, self.dq_dtype)`，`sdQ_layout.outer`。 [flash_bwd_mla_dq_dqv_sm100.py 第 599 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L599)

<a id="args-134fd3b367c366"></a> `dQdQvGemmKernel.kernel`：`cute.recast_ptr(sV.iterator, sdQv_layout.inner, self.dq_dtype)`，`sdQv_layout.outer`。 [flash_bwd_mla_dq_dqv_sm100.py 第 605 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L605)

<a id="args-238c5d0a5b34ea"></a> `dQdQvGemmKernel.kernel`：`tdQvtAcc_ptr`，`tdQvtAcc_fake.layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 873 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L873)

<a id="args-013a9a4616a2ad"></a> `dQdQvGemmKernel.kernel`：`tmem_ptr`，`tdQtAcc_fake.layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 867 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L867)

<a id="args-e0751d92a54a0c"></a> `domain_offset_aligned`：`new_ptr`，`tensor.layout`。 [utils.py 第 201 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L201)

<a id="args-ccfbc9b14281c1"></a> `exchange`：`smem.iterator`，`smem_load_layout`。 [hadamard.py 第 584 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L584)

<a id="args-150e27ac7cce9a"></a> `exchange`：`smem.iterator`，`smem_store_layout`。 [hadamard.py 第 583 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L583)

<a id="args-63dd5f4aef378c"></a> `expand`：`a.iterator`，`cute.make_layout(shape, stride=stride)`。 [layout_utils.py 第 37 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L37)

<a id="args-415ff1ee953fc9"></a> `get_cute_packed_mask_aux_vec._mod`：`packed.iterator`，`cute.make_layout(packed.shape, stride=(cute.assume(b_str, divby=4), cute.assume(m_str, divby=4), 1))`。 [mask_mod_definitions.py 第 664 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L664)

<a id="args-be9180e301c072"></a> `kernel`：`tmem_ptr`，`tCtAcc.layout`。 [dense_gemm_2.py 第 212 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L212)

<a id="args-6d3a8b85c0ea58"></a> `load_scalar_or_pointer`：`x`，`cute.make_layout(1)`。 [utils.py 第 22 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L22)

<a id="args-a9c20fb39ba855"></a> `make_acc_tensor_mn_view`：`acc.iterator`，`convert_layout_acc_mn(acc.layout, transpose=transpose)`。 [layout_utils.py 第 200 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L200)

<a id="args-7045a7bbba1a56"></a> `make_packgqa_tiled_tma_atom`：`T.iterator`，`cute.make_layout(shape_packed, stride=stride_packed)`。 [pack_gqa.py 第 82 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L82)

<a id="args-e49172d37cef3f"></a> `mma_partition_A_vec`：`sVec.iterator`，`cute.make_layout(shape, stride=stride)`。 [layout_utils.py 第 309 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L309)

<a id="args-dc84db1f30c944"></a> `mma_partition_C_vec`：`sVec.iterator`，`cute.make_layout(shape, stride=stride)`。 [layout_utils.py 第 292 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L292)

<a id="args-7887841a7dbacf"></a> `pack_gqa_layout`：`T.iterator`，`cute.make_layout(shape_packed, stride=stride_packed)`。 [pack_gqa.py 第 40 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L40)

<a id="args-271ade11109295"></a> `partition_D_position_independent`：`swizzle_ptr(thr_copy.partition_D(tensor).iterator)`，`thr_copy.partition_D(as_position_independent_swizzle_tensor(tensor)).layout`。 [copy_utils.py 第 431 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L431)

<a id="args-5d45bbe3b832dd"></a> `partition_S_position_independent`：`swizzle_ptr(thr_copy.partition_S(tensor).iterator)`，`thr_copy.partition_S(as_position_independent_swizzle_tensor(tensor)).layout`。 [copy_utils.py 第 438 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L438)

<a id="args-928cf2db402eea"></a> `reshape_acc_to_frgA`：`acc.iterator`，`convert_layout_acc_frgA(acc.layout)`。 [layout_utils.py 第 251 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L251)

<a id="args-e68b6fb48cd30d"></a> `reshape_acc_to_mn`：`acc.iterator`，`convert_layout_acc_mn(acc.layout, transpose=transpose)`。 [layout_utils.py 第 204 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L204)

<a id="args-8dcdff01e9902f"></a> `select`：`a.iterator`，`cute.select(a.layout, mode)`。 [layout_utils.py 第 18 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L18)

<a id="args-826c01af3a0ff1"></a> `select_tensor_10`：`t.iterator.align(t.iterator.max_alignment)`，`cute.make_layout((t.layout.shape[1], t.layout.shape[0]) + t.layout.shape[2:], stride=(t.layout.stride[1], t.layout.stride[0]) + t.layout.stride[2:])`。 [helpers.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L103)

<a id="args-cb435b8b9e0c2d"></a> `smem_load_bf16x8_sw128`：`aligned_ptr`，`cute.make_layout((8,), stride=(1,))`。 [chunk_wy_dqkg_sm100.py 第 138 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L138)

<a id="args-8488df9ae59f4f"></a> `smem_load_f32x4_sw128`：`aligned_ptr`，`cute.make_layout((4,), stride=(1,))`。 [chunk_wy_dqkg_sm100.py 第 205 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L205)

<a id="args-70268df7eac28e"></a> `smem_store_bf16x8_sw128`：`smem_ptr`，`cute.make_layout((8,), stride=(1,))`。 [chunk_wy_dqkg_sm100.py 第 170 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L170)

<a id="args-375dbc17656f2d"></a> `smem_store_f32x4_sw128`：`smem_ptr`，`cute.make_layout((4,), stride=(1,))`。 [chunk_wy_dqkg_sm100.py 第 230 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L230)

<a id="args-0767f7e9413509"></a> `test_tmem_store_shapes`：`tmem_ptr`，`tmem_tensor.layout`。 [minimal_tmem_shape.py 第 57 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/minimal_tmem_shape.py#L57)

<a id="args-d4c1273f6e87ed"></a> `unpack_gqa_layout`：`T.iterator`，`cute.make_layout(shape_unpacked, stride=stride_unpacked)`。 [pack_gqa.py 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L112)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
