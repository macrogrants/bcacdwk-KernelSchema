# cute.make_layout · 调用时的参数与作用域（14）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-630a006ff0b3c1"></a> `build_mla_fp8_launch_params`：`config.cluster_shape_mnk`。 [collective_builder.py 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L628)

<a id="args-97936261517fb8"></a> `build_mla_launch_params`：`config.cluster_shape_mnk`。 [collective_builder.py 第 354 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L354)

<a id="args-ca54047566bfc8"></a> `concat_layout`：`tuple((l.shape for l in layouts))`，`stride=tuple((l.stride for l in layouts))`。 [layout_utils.py 第 162 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L162)

<a id="args-d99482ef6bbf73"></a> `concat_to_interleave`：`shape`，`stride=stride`。 [layout_utils.py 第 31 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L31)

<a id="args-b9a7fc24462dd2"></a> `convert_layout_acc_frgA`：`((l.shape[0][0], l.shape[0][1], l.shape[0][2][0]), l.shape[1], (l.shape[0][2][1], l.shape[2]))`，`stride=((l.stride[0][0], l.stride[0][1], l.stride[0][2][0]), l.stride[1], (l.stride[0][2][1], l.stride[2]))`。 [layout_utils.py 第 219 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L219)

<a id="args-a7d5512a72550c"></a> `convert_layout_acc_frgA`：`((l.shape[0][0], l.shape[0][1], l.shape[2][0]), l.shape[1], l.shape[2][1])`，`stride=((l.stride[0][0], l.stride[0][1], l.stride[2][0]), l.stride[1], l.stride[2][1])`。 [layout_utils.py 第 235 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L235)

<a id="args-55edce1ffff867"></a> `convert_layout_acc_mn`：`acc_layout.shape`。 [layout_utils.py 第 173 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L173)

<a id="args-527f9cf8a1a686"></a> `convert_layout_acc_mn`：`shape`，`stride=stride`。 [layout_utils.py 第 195 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L195)

<a id="args-4dab63ad5616de"></a> `convert_layout_zero_stride`：`new_shape`，`stride=new_stride`。 [layout_utils.py 第 273 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L273)

<a id="args-6d84760858889c"></a> `copy_partition_D_vec`：`shape`，`stride=stride`。 [layout_utils.py 第 343 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L343)

<a id="args-acce2d4e29d91e"></a> `copy_partition_S_vec`：`shape`，`stride=stride`。 [layout_utils.py 第 326 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L326)

<a id="args-174e3c52146c49"></a> `create_ragged_tensor_for_tma`：`new_shape`，`stride=new_stride`。 [copy_utils.py 第 359 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L359)

<a id="args-019b463e7e780f"></a> `dKGemmKernel.__call__`：`(*self.cluster_shape_mn, 1)`。 [flash_bwd_mla_dk_sm100.py 第 193 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L193)

<a id="args-0f3a6cf5037c8e"></a> `dKGemmKernel.__call__`：`(1,)`。 [flash_bwd_mla_dk_sm100.py 第 331 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L331)

<a id="args-75fba9301b82ce"></a> `dKGemmKernel.__call__`：`(128,)`。 [flash_bwd_mla_dk_sm100.py 第 332 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L332)

<a id="args-1e5dabe680d298"></a> `dKGemmKernel.__call__`：`(cute.arch.WARP_SIZE,)`。 [flash_bwd_mla_dk_sm100.py 第 321 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L321)

<a id="args-7cbb102c5150e2"></a> `dKGemmKernel.__call__`：`(self.mma_tiler_dK[0] // self.atom_thr_size, self.num_I_stage)`。 [flash_bwd_mla_dk_sm100.py 第 240 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L240)

<a id="args-0e68ea31887a28"></a> `dKGemmKernel.__call__`：`(vector_elts_dK,)`。 [flash_bwd_mla_dk_sm100.py 第 322 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L322)

<a id="args-68b6268a1a4c07"></a> `dKGemmKernel.__call__`：`128`。 [flash_bwd_mla_dk_sm100.py 第 210 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L210)

<a id="args-f1eeb9494db0ed"></a> `dKGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [flash_bwd_mla_dk_sm100.py 第 630 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L630)

<a id="args-c2eaf3ed764b1c"></a> `dKGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [flash_bwd_mla_dk_sm100.py 第 641 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L641)

<a id="args-c87acd3b1d8dc6"></a> `dQdQvGemmKernel.__call__`：`(*self.cluster_shape_mn, 1)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L234)

<a id="args-f0f22d58fa643d"></a> `dQdQvGemmKernel.__call__.group_batch_seqlen`：`(t.shape[1], t.shape[0], *t.shape[2:])`，`stride=(t.stride[1], t.stride[0], *t.stride[2:])`。 [flash_bwd_mla_dq_dqv_sm100.py 第 163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L163)

<a id="args-cfc4555842f031"></a> `dQdQvGemmKernel.__call__.static_reshape`：`(*static_shapes, t.shape[0])`，`stride=(*(t.stride[i] for i in static_modes), t.stride[0])`。 [flash_bwd_mla_dq_dqv_sm100.py 第 184 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L184)

<a id="args-f21378c884147e"></a> `dQdQvGemmKernel.epilogue_gmem_copy_and_partition`：`1`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1260 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1260)

<a id="args-7e431bc8337c1a"></a> `dQdQvGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [flash_bwd_mla_dq_dqv_sm100.py 第 645 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L645)

<a id="args-daef4928d06d42"></a> `exchange`：`(ept, 1)`。 [hadamard.py 第 605 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L605)

<a id="args-e9d57bb3d3ca3f"></a> `exchange`：`(radix, ept // radix)`。 [hadamard.py 第 603 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L603)

<a id="args-fc3141b37b8995"></a> `exchange`：`(threads_per_transform, (radix, ept // radix))`，`stride=(radix, (1, threads_per_transform * radix))`。 [hadamard.py 第 573 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L573)

<a id="args-511e2512cc2774"></a> `exchange`：`(threads_per_transform, ept)`。 [hadamard.py 第 570 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L570)

<a id="args-316f3feb0c2e0f"></a> `expand`：`shape`，`stride=stride`。 [layout_utils.py 第 37 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L37)

<a id="args-4a88a6819fee07"></a> `gather_k_get_tma_copy_fn`：`4`。 [copy_utils.py 第 1455 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1455)

<a id="args-ead96fd22e9ede"></a> `gather_k_get_tma_copy_fn`：`num_warps`。 [copy_utils.py 第 1454 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1454)

<a id="args-85e9f6febef6b6"></a> `gather_m_get_tma_copy_fn`：`4`。 [copy_utils.py 第 1406 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1406)

<a id="args-dbabf85e70e7b8"></a> `gather_m_get_tma_copy_fn`：`num_warps`。 [copy_utils.py 第 1405 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1405)

<a id="args-cbb9df9ee06948"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`(ILP4, vec_size)`，`stride=(vec_size, 1)`。 [gdn_decode_bf16_state.py 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L244)

<a id="args-879895fdcda94a"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`(ILP4,)`，`stride=(1,)`。 [gdn_decode_bf16_state.py 第 266 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L266)

<a id="args-a1d6bc7d5520f6"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`(T, 2)`，`stride=(2, 1)`。 [gdn_decode_bf16_state.py 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L233)

<a id="args-605c7b1df4110f"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`(T, K)`，`stride=(K + 8, 1)`。 [gdn_decode_bf16_state.py 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L227)

<a id="args-c9536a5e75d19d"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`(vec_size,)`，`stride=(1,)`。 [gdn_decode_bf16_state.py 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L238)

<a id="args-9bb32dca7689e9"></a> `gdn_decode_kernel_big_batch_nontranspose`：`(TILE_K_NT,)`，`stride=(1,)`。 [gdn_decode_nontranspose.py 第 337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L337)

<a id="args-23ea25799d5e5e"></a> `gdn_decode_kernel_big_batch_nontranspose`：`(TILE_V_NT,)`，`stride=(1,)`。 [gdn_decode_nontranspose.py 第 335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L335)

<a id="args-ef0a96f2de8035"></a> `gdn_decode_kernel_big_batch_pretranspose`：`(V,)`。 [gdn_decode_pretranspose.py 第 419 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L419)

<a id="args-cf721db90f1e86"></a> `gdn_decode_kernel_big_batch_pretranspose`：`(vec_size,)`，`stride=(1,)`。 [gdn_decode_pretranspose.py 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L425)

<a id="args-ad791247d3e61a"></a> `gdn_decode_kernel_small_batch_nontranspose`：`(TILE_K_NT,)`，`stride=(1,)`。 [gdn_decode_nontranspose.py 第 106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L106)

<a id="args-678094ad87a1d4"></a> `gdn_decode_kernel_small_batch_nontranspose`：`(TILE_V_SMALL_NT,)`，`stride=(1,)`。 [gdn_decode_nontranspose.py 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L104)

<a id="args-ef6c87196c7ff1"></a> `gdn_decode_kernel_small_batch_pretranspose`：`(V,)`。 [gdn_decode_pretranspose.py 第 97 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L97)

<a id="args-a51149705cb6d9"></a> `gdn_decode_kernel_small_batch_pretranspose`：`(vec_size,)`，`stride=(1,)`。 [gdn_decode_pretranspose.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L103)

<a id="args-0421c280b52858"></a> `gdn_verify_kernel_mtp`：`(8, vec_size)`，`stride=(vec_size, 1)`。 [gdn_decode_mtp.py 第 311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L311)

<a id="args-132d976b323196"></a> `gdn_verify_kernel_mtp`：`(T, K)`，`stride=(K + 8, 1)`。 [gdn_decode_mtp.py 第 285 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L285)

<a id="args-4a931d7056e79f"></a> `gdn_verify_kernel_mtp`：`(T, tile_v)`，`stride=(tile_v, 1)`。 [gdn_decode_mtp.py 第 294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L294)

<a id="args-4ba25410405e1f"></a> `gdn_verify_kernel_mtp`：`(T,)`。 [gdn_decode_mtp.py 第 290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L290)

<a id="args-7d68676244b90b"></a> `gdn_verify_kernel_mtp`：`(vec_size,)`，`stride=(1,)`。 [gdn_decode_mtp.py 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L303)

<a id="args-97cb176fa266ff"></a> `gdn_verify_kernel_mtp_inline`：`(8, vec_size)`，`stride=(vec_size, 1)`。 [gdn_decode_mtp.py 第 1724 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1724)

<a id="args-a7ab07fd8e0e2c"></a> `gdn_verify_kernel_mtp_inline`：`(T, tile_v)`，`stride=(tile_v, 1)`。 [gdn_decode_mtp.py 第 1709 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1709)

<a id="args-189fa3fd38ed98"></a> `gdn_verify_kernel_mtp_inline`：`(T, vec_size)`，`stride=(vec_size, 1)`。 [gdn_decode_mtp.py 第 2164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2164)

<a id="args-60eab17c2cfc3d"></a> `gdn_verify_kernel_mtp_inline`：`(T,)`，`stride=(1,)`。 [gdn_decode_mtp.py 第 1784 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1784)

<a id="args-d785584db5e34a"></a> `gdn_verify_kernel_mtp_inline`：`(vec_size,)`，`stride=(1,)`。 [gdn_decode_mtp.py 第 1717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1717)

<a id="args-6c246541179ab9"></a> `gdn_wide_vec_kernel`：`(ILP_ROWS, vec)`，`stride=(vec, 1)`。 [gdn_decode_bf16_state.py 第 971 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L971)

<a id="args-eb6dfb6ef6b4e9"></a> `gdn_wide_vec_kernel`：`(ILP_ROWS,)`，`stride=(1,)`。 [gdn_decode_bf16_state.py 第 1000 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1000)

<a id="args-61bcac059c3196"></a> `gdn_wide_vec_kernel`：`(T, 2)`，`stride=(2, 1)`。 [gdn_decode_bf16_state.py 第 965 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L965)

<a id="args-5790a107a6c136"></a> `gdn_wide_vec_kernel`：`(T, K)`，`stride=(K + 8, 1)`。 [gdn_decode_bf16_state.py 第 959 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L959)

<a id="args-a815653a2b3aab"></a> `gdn_wide_vec_kernel`：`(vec,)`，`stride=(1,)`。 [gdn_decode_bf16_state.py 第 973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L973)

<a id="args-13b78f8a6c4165"></a> `gdn_wide_vec_kernel_t1`：`(ILP_ROWS, vec)`，`stride=(vec, 1)`。 [gdn_decode_bf16_state.py 第 2013 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2013)

<a id="args-f60ed7640b08e0"></a> `gdn_wide_vec_kernel_t1`：`(T, 3)`，`stride=(3, 1)`。 [gdn_decode_bf16_state.py 第 2007 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2007)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
