# Python 调用 · 流水、张量和测试实参（14）

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-260f80ce2a78f9"></a> `dQdQvGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L321)

<a id="python-0b4d3843803c49"></a> `dQdQvGemmKernel.__call__`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L327)

<a id="python-5ea82c0fedcf72"></a> `dQdQvGemmKernel.kernel`。用双侧阶段状态连接 TMA 数据就绪与 UMMA 使用。本处传入 屏障存储 `storage.mbar_ptr_dS.data_ptr()`，环形缓冲级数 `self.num_stages_dS`，生产参与组 `mma_warp`，消费参与组 `tma_warp`，该阶段预期事务字节 `self.num_tma_load_bytes`，参与 CTA 排布 `cluster_layout_vmnk`，是否推迟初始化同步 `True`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L517)

<a id="python-f789c8d5dd6315"></a> `declare_ptx_smem_desc`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `32`，`16`，`tCrA_layout`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L993)

<a id="python-9f41935bfa7502"></a> `declare_ptx_smem_desc`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `32`，`16`，`tCrA_layout`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L968)

<a id="python-56f0c22dc79841"></a> `exchange`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `log_threads_in_phase`，`log_vecsize`，`bit_shift - log_vecsize`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L580)

<a id="python-5888ab5aece1ba"></a> `frag_layout_swizzle_16b_to_8b`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2477)

<a id="python-73092202d5ef41"></a> `frag_layout_swizzle_16b_to_8b`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2479)

<a id="python-4921b774125782"></a> `frag_layout_swizzle_16b_to_8b_trans`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2486)

<a id="python-3256a2ac9efb6f"></a> `frag_layout_swizzle_16b_to_8b_trans`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2488)

<a id="python-fc243741a0da8f"></a> `frag_layout_swizzle_16b_to_8b_trans`。取得当前线程的 warp lane 号。本接口在此不传数据实参。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2490)

<a id="python-ae414bdf1a0608"></a> `gated_delta_rule_mtp`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。本处传入 `run_gdn_decode_bf16state_mtp_ilp4`，`h_`，`inter_`，`A_log_`，`a_`，`dt_bias_`，`q_`，`k_`，`v_`，`b_`，`o_`，`h0_idx_`，`h0_out_idx_`，`acc_steps_`，`ssm_idx_`，`softplus_beta`，`softplus_threshold`，`scale`，`HV`，`T`，`H`，`K`，`V`，`tile_v`，`use_qk_l2norm_in_kernel`，`disable_state_update`，`cache_intermediate_states`，`use_packed_fma`，`same_pool`，`disable_output`，`per_request_accepted_steps`，`per_token_pool_scatter`，`per_token_pool_scatter_flat`，`stream`，options `'--enable-tvm-ffi --generate-line-info --opt-level 3'`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3850)

<a id="python-32f701bc86d6ea"></a> `gated_delta_rule_mtp_wide_vec`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。本处传入 `_run_wide_vec`，`h_`，`inter_`，`A_log_`，`a_`，`dt_bias_`，`q_`，`k_`，`v_`，`b_`，`o_`，`h0_idx_`，`h0_out_idx_`，`acc_steps_`，`ssm_idx_`，`softplus_beta`，`softplus_threshold`，`scale`，`HV_val`，`T_val`，`H_val`，`K_val`，`V_val`，`tile_v`，`use_qk_l2norm_in_kernel`，`effective_disable_final`，`cache_intermediate_states`，`use_packed_fma`，`same_pool`，`disable_output`，`recovery_steps`，`per_request_accepted_steps`，`per_token_pool_scatter`，`per_token_pool_scatter_flat`，`stream`，options `'--enable-tvm-ffi --generate-line-info --opt-level 3'`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3206)

<a id="python-832fd0d0c0408b"></a> `gated_delta_rule_t1_wide_vec`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。本处传入 `_run_wide_vec_t1`，`h_`，`inter_`，`A_log_`，`a_`，`dt_bias_`，`q_`，`k_`，`v_`，`b_`，`o_`，`h0_idx_`，`h0_out_idx_`，`softplus_beta`，`softplus_threshold`，`scale`，`HV_val`，`T_val`，`H_val`，`K_val`，`V_val`，`tile_v`，`use_qk_l2norm_in_kernel`，`effective_disable_final`，`cache_intermediate_states`，`use_packed_fma`，`same_pool`，`stream`，options `'--enable-tvm-ffi --generate-line-info --opt-level 3'`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3467)

<a id="python-e536c64281ac73"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。取自然对数。本处传入 `cutlass.Float32(1.0) + exp_beta_x_pre`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L350)

<a id="python-403ceb99f3a0bc"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。取自然对数。本处传入 `cutlass.Float32(1.0) + exp_beta_x_val`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L460)

<a id="python-45dc3c447a3f3c"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。取自然对数。本处传入 `cutlass.Float32(1.0) + exp_beta_x_val`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L517)

<a id="python-83da1c2b4ff830"></a> `gdn_decode_kernel_big_batch_nontranspose`。取自然对数。本处传入 `log_input`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L376)

<a id="python-8614e03eda7e0a"></a> `gdn_decode_kernel_big_batch_pretranspose`。取自然对数。本处传入 `log_input`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L538)

<a id="python-0a43efa3a72abb"></a> `gdn_decode_kernel_small_batch_nontranspose`。取自然对数。本处传入 `log_input`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L146)

<a id="python-4d42e37cb6238c"></a> `gdn_decode_kernel_small_batch_pretranspose`。取自然对数。本处传入 `log_input`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L226)

<a id="python-f627e56cc30875"></a> `gdn_verify_kernel_mtp`。取自然对数。本处传入 `cutlass.Float32(1.0) + exp_beta_x`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L419)

<a id="python-61d95e2e76766f"></a> `gdn_verify_kernel_mtp_inline`。取自然对数。本处传入 `cutlass.Float32(1.0) + exp_beta_x_val`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1795)

<a id="python-f8cba24c5028ff"></a> `gdn_wide_vec_kernel`。取自然对数。本处传入 `cutlass.Float32(1.0) + exp_beta_x_pre`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1174)

<a id="python-b4e9e53d8ae3ca"></a> `gdn_wide_vec_kernel_t1`。取自然对数。本处传入 `cutlass.Float32(1.0) + exp_beta_x_pre`，fastmath `True`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2137)

<a id="python-ea46437ea81741"></a> `gemm`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L114)

<a id="python-698a1c537adf0b"></a> `gemm`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L104)

<a id="python-91dd172eed956e"></a> `gemm`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L84)

<a id="python-b925e624251ed8"></a> `gemm_ptx`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L136)

<a id="python-1805c3a61d0c57"></a> `gemm_ptx`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L115)

<a id="python-50887271624d65"></a> `gemm_ptx`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L152)

<a id="python-89bb4b6b6bc322"></a> `gemm_ptx`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L131)

<a id="python-392bfa47f12855"></a> `gemm_ptx_loop`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L252)

<a id="python-88c6c92a28ec4f"></a> `gemm_ptx_loop`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L230)

<a id="python-11e185552f5390"></a> `gemm_ptx_loop`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L268)

<a id="python-f9353023ef9691"></a> `gemm_ptx_loop`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L246)

<a id="python-4f6bc114478621"></a> `gemm_ptx_partial`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L424)

<a id="python-ff3179ce030678"></a> `gemm_ptx_partial`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L401)

<a id="python-268f439102458f"></a> `gemm_ptx_partial`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L440)

<a id="python-f29784b0b025b7"></a> `gemm_ptx_partial`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L417)

<a id="python-3c6d666e9fa616"></a> `gemm_ptx_partial`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `32`，`tCrA.element_type.width`，`tCrA.layout`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L454)

<a id="python-74c51f1d20e5c5"></a> `gemm_ptx_partial`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `32`，`tCrA.element_type.width`，`tCrA.layout`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L431)

<a id="python-4f2baf020fe381"></a> `gemm_ptx_partial1`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L643)

<a id="python-d83dfd9be15666"></a> `gemm_ptx_partial1`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.a_dtype.width`，`sA_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L619)

<a id="python-fdfa8890cf17f5"></a> `gemm_ptx_partial1`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L658)

<a id="python-d627caee2d639f"></a> `gemm_ptx_partial1`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `128`，`op.b_dtype.width`，`sB_layout[0]`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L634)

<a id="python-49f877d00c3896"></a> `gemm_ptx_precomputed`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `32`，`16`，`tCrA_layout`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L826)

<a id="python-fe6b619a037d67"></a> `gemm_ptx_precomputed`。按新元素宽度重解释 layout，检查向量宽度和连续 mode。本处传入 `32`，`16`，`tCrA_layout`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L801)

<a id="python-6b3c270def5e01"></a> `gemm_ptx_w_idx`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L81)

<a id="python-28a547bb86234a"></a> `gemm_ptx_w_idx`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L61)

<a id="python-8f50ee537722bc"></a> `gemm_sm100`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L29)

<a id="python-657a1847c6851e"></a> `gemm_w_idx`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L53)

<a id="python-a181fbec3f84fe"></a> `gemm_w_idx`。构造具名矩阵运算的基础 atom。本处传入 `tiled_mma.op`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L33)

<a id="python-4b6a02c822ca63"></a> `get_copy_atom`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L47)

<a id="python-3bde22bb9a25ee"></a> `get_copy_atom`。发起 global→shared 的线程级异步搬运，提交与等待由调用处显式安排。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L217)

<a id="python-47d8be4cb32763"></a> `get_cute_dsl_compiled_masked_gemm_kernel`。按提供的 host 签名、constexpr 和目标编译 DSL，可运行输入仍须满足编译时假设。本处传入 `MaskedBatchedMatmulCuteDSL`（`m`=`m`, `n`=`n`, `k`=`k`, `l`=`l`, `a_major`=`a_major`, `b_major`=`b_major`, `c_major`=`c_major`, `ab_dtype`=`ab_dtype`, `sf_dtype`=`sf_dtype`, `c_dtype`=`c_dtype`, `alpha_dtype`=`alpha_dtype`, `sf_vec_size`=`sf_vec_size`, `mma_tiler_mn`=`mma_tiler_mn`, `cluster_shape_mn`=`cluster_shape_mn`, `sm_count`=`sm_count`, `sm_version`=`sm_version`, `num_ranks`=`num_ranks`, `is_combine_fusion`=`is_combine_fusion`, `is_swap_ab`=`is_swap_ab`），`*get_cute_pointers(None)`，`cutlass_torch.current_stream()`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3422)

<a id="python-635590bf1f8226"></a> `get_smem_layout_atom`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `swizzle_bits`，`swizzle_base`，`swizzle_base`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/ampere_helpers.py#L30)

<a id="python-c45e56371446a8"></a> `get_smem_layout_atom`。由所选位段生成 swizzle 映射以重新分布地址。本处传入 `swizzle_bits`，`swizzle_base`，`swizzle_base`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L26)

<a id="python-999938f5764a75"></a> `get_smem_store_atom`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `transpose`，num_matrices `4`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L230)

<a id="python-b89f125e31f2ff"></a> `get_smem_store_atom`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `transpose`，num_matrices `4`。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L313)

<a id="python-e9fb0c3f9b88f3"></a> `get_smem_store_atom`。warp 把 8×8 的 16 位矩阵片段写入 shared，线程映射与转置取当前 atom。本处传入 transpose `transpose`，num_matrices `4`。 [原调用](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L255)

<a id="python-50e82891ef3943"></a> `go`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本接口在此不传数据实参。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L70)

<a id="python-ac8b93bb8601e0"></a> `hooked_PersistentTileSchedulerParams_init`。为复用的除数预计算快速 divmod 所需参数。本处传入 `cluster_count_m`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L260)

<a id="python-4a5f16402609ce"></a> `hooked_PersistentTileSchedulerParams_init`。为复用的除数预计算快速 divmod 所需参数。本处传入 `cluster_count_m`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L260)

<a id="python-96519fc5e7fcf3"></a> `hooked_PersistentTileSchedulerParams_init`。为复用的除数预计算快速 divmod 所需参数。本处传入 `cluster_count_n`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L265)

<a id="python-c69df03a639a26"></a> `hooked_PersistentTileSchedulerParams_init`。为复用的除数预计算快速 divmod 所需参数。本处传入 `cluster_count_n`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L265)

<a id="python-0d2e1f63e8715f"></a> `hooked_PersistentTileSchedulerParams_init`。为复用的除数预计算快速 divmod 所需参数。本处传入 `problem_layout_size`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L255)

<a id="python-eef30c8fa7340e"></a> `hooked_PersistentTileSchedulerParams_init`。为复用的除数预计算快速 divmod 所需参数。本处传入 `problem_layout_size`，loc `loc`，ip `ip`。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L255)

<a id="python-233a77d32335c6"></a> `host_function`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L590)

<a id="python-87c12f22552267"></a> `host_function`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L666)

<a id="python-c8b3d81c5da715"></a> `host_function`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L629)

<a id="python-a6d571b7221d99"></a> `host_function`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L728)

<a id="python-7e84a245991b40"></a> `host_function`。从 shared 将 tile 写入 global，跟踪 bulk group 完成后再复用源。本接口在此不传数据实参。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L672)

<a id="python-457c0c67b39916"></a> `host_function`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `tcgen05.CtaGroup.ONE`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L339)

<a id="python-9f1d584af0e851"></a> `host_function`。以 tensor map 从 global 向 shared 装载 tile，完成由目的端 mbarrier 记账。本处传入 `tcgen05.CtaGroup.ONE`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L473)

<a id="python-b7c6cbddb29c78"></a> `host_function`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 `io_dtype`，`acc_dtype`，`mma_inst_shape_mnk`，`tcgen05.CtaGroup.ONE`，`tcgen05.OperandSource.SMEM`，`tcgen05.OperandMajorMode.K`，`tcgen05.OperandMajorMode.K`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L311)

<a id="python-405b54af3e2e8a"></a> `host_function`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 `io_dtype`，`acc_dtype`，`mma_inst_shape_mnk`，`tcgen05.CtaGroup.ONE`，`tcgen05.OperandSource.SMEM`，`tcgen05.OperandMajorMode.K`，`tcgen05.OperandMajorMode.K`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L365)

<a id="python-826b510d3a4a88"></a> `host_function`。选择支持 FP16/BF16 的 warp 级 MMA atom，形状与累加类型由实例决定。本处传入 `io_dtype`，`acc_dtype`，`mma_inst_shape_mnk`，`tcgen05.CtaGroup.ONE`，`tcgen05.OperandSource.SMEM`，`tcgen05.OperandMajorMode.K`，`tcgen05.OperandMajorMode.K`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L427)

<a id="python-af6cb0922ebfb9"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L304)

<a id="python-2b9df114dccbcf"></a> `kernel`。同步参与者；范围和到达契约取实际 pipeline 对象。本处传入 屏障编号 `1`。 [原调用](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L484)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
