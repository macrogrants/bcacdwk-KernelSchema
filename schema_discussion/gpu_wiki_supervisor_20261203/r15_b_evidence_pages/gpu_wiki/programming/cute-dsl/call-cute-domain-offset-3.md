# cute.domain_offset · 调用时的参数与作用域（3）

将逻辑访问域平移指定坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-dadcfd9780eab8"></a> `LoaderRole.run`：`logical_offset_mQ`，`mQ_qdl`。 [loader_tma.py 第 199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L199)

<a id="args-562e3b3dd4b614"></a> `LoaderRole.run`：`logical_offset_mV`，`mV_dkl`。 [loader_tma.py 第 212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L212)

<a id="args-ac1d51f644a3f6"></a> `RotaryKernel.kernel`：`(None, self.dim // 2, None)`，`sX0`。 [rotary.py 第 247 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L247)

<a id="args-71b4416640f2b5"></a> `RotaryKernel.kernel`：`(offset, None)`，`mCos`。 [rotary.py 第 185 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L185)

<a id="args-2f6ca2054e0adb"></a> `RotaryKernel.kernel`：`(offset, None)`，`mSin`。 [rotary.py 第 186 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L186)

<a id="args-31c9fa6307917c"></a> `RotaryKernel.kernel`：`(seq_start, None, None)`，`mO`。 [rotary.py 第 179 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L179)

<a id="args-dbfe19a6774df3"></a> `RotaryKernel.kernel`：`(seq_start, None, None)`，`mX`。 [rotary.py 第 178 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L178)

<a id="args-b8bd0ea63bb30b"></a> `SeqlenInfo.offset_batch`：`idx`，`mT`。 [seqlen_info.py 第 63 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L63)

<a id="args-261992aa0cf618"></a> `SeqlenInfoQK.offset_batch_K`：`idx`，`mK`。 [seqlen_info.py 第 204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L204)

<a id="args-6783d95bd68653"></a> `SeqlenInfoQK.offset_batch_Q`：`idx`，`mQ`。 [seqlen_info.py 第 164 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L164)

<a id="args-d93ffa92f2c5f0"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`(token_idx, coord_n, 0)`，`out`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2091 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2091)

<a id="args-9d43da30b1285f"></a> `SoftmaxRole.run`：`(0, i * self.qk_mma_tiler[1])`，`cS`。 [softmax.py 第 613 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L613)

<a id="args-d6bcce3adf2dd8"></a> `SoftmaxRole.run`：`logical_offset`，`cS_base`。 [softmax.py 第 598 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L598)

<a id="args-3553e24fde736e"></a> `VarlenManager.offset_batch_A`：`(None, offset)`，`mA_mkl`。 [varlen_utils.py 第 99 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L99)

<a id="args-e986236c77ea69"></a> `VarlenManager.offset_batch_A`：`(params.cu_seqlens_m[batch_idx], None)`，`mA_mkl`。 [varlen_utils.py 第 94 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L94)

<a id="args-65b8e5259e8431"></a> `VarlenManager.offset_batch_AIdx`：`(params.cu_seqlens_k[batch_idx],)`，`params.mAIdx`。 [varlen_utils.py 第 120 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L120)

<a id="args-d6db31f45a1a29"></a> `VarlenManager.offset_batch_AIdx`：`(params.cu_seqlens_m[batch_idx],)`，`params.mAIdx`。 [varlen_utils.py 第 118 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L118)

<a id="args-561bc07aff8530"></a> `VarlenManager.offset_batch_B`：`(None, offset)`，`mB_nkl`。 [varlen_utils.py 第 162 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L162)

<a id="args-1ebe0a21632b59"></a> `VarlenManager.offset_batch_SFA`：`((0, offset_tile), None)`，`mSFA_mkl`。 [varlen_utils.py 第 139 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L139)

<a id="args-c2461043180950"></a> `VarlenManager.offset_batch_SFA`：`(None, (0, offset_tile))`，`mSFA_mkl`。 [varlen_utils.py 第 142 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L142)

<a id="args-bc1842fe52181c"></a> `VarlenManager.offset_batch_SFB`：`(None, (0, offset_tile))`，`mSFB_nkl`。 [varlen_utils.py 第 152 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L152)

<a id="args-0149faa0442ce9"></a> `VarlenManager.offset_batch_epi`：`(offset, None)`，`mD_mnl`。 [varlen_utils.py 第 183 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L183)

<a id="args-ae9839781b448b"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`(blk_tok, cutlass.Int32(0))`，`tma_tensor_q[None, None, q_head_idx]`。 [delta_rule_sm120.py 第 516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L516)

<a id="args-0641adcd99952b"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`(cutlass.Int32(0), blk_tok)`，`tma_tensor_k[None, None, k_head_idx]`。 [delta_rule_sm120.py 第 491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L491)

<a id="args-d7b98a52cfec0a"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`(cutlass.Int32(0), blk_tok)`，`tma_tensor_v[None, None, v_head_idx]`。 [delta_rule_sm120.py 第 541 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L541)

<a id="args-e76f4cfd751601"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`(blk_tok, cutlass.Int32(0))`，`tma_tensor_q[None, None, q_head_idx]`。 [delta_rule_sm90.py 第 505 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L505)

<a id="args-b91280c344280a"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`(cutlass.Int32(0), blk_tok)`，`tma_tensor_k[None, None, k_head_idx]`。 [delta_rule_sm90.py 第 480 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L480)

<a id="args-e76c826780650f"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`(cutlass.Int32(0), blk_tok)`，`tma_tensor_v[None, None, v_head_idx]`。 [delta_rule_sm90.py 第 530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L530)

<a id="args-1aeecfd924239e"></a> `_get_curr_blocksparse_tensors_varlen`：`curr_block_idx_offset`，`full_block_idx[head_idx, None]`。 [block_sparse_utils.py 第 39 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L39)

<a id="args-06f7502e2dbeeb"></a> `_get_curr_blocksparse_tensors_varlen`：`curr_block_idx_offset`，`mask_block_idx[head_idx, None]`。 [block_sparse_utils.py 第 36 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L36)

<a id="args-a032381e1cd5a7"></a> `create_ragged_tensor_for_tma`：`ptr_offset`，`T`。 [copy_utils.py 第 358 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L358)

<a id="args-e0e9c78ba4bdb4"></a> `dQdQvGemmKernel.kernel`：`(0, (0, batch_idx))`，`mK`。 [flash_bwd_mla_dq_dqv_sm100.py 第 797 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L797)

<a id="args-c80ff1557cf6f4"></a> `dQdQvGemmKernel.kernel`：`(0, (0, batch_idx))`，`mV_cta`。 [flash_bwd_mla_dq_dqv_sm100.py 第 798 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L798)

<a id="args-e0e77bce0da139"></a> `dQdQvGemmKernel.kernel`：`(0, k_batch_offset)`，`mK`。 [flash_bwd_mla_dq_dqv_sm100.py 第 793 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L793)

<a id="args-39f8816f5b2462"></a> `dQdQvGemmKernel.kernel`：`(0, k_batch_offset)`，`mV_cta`。 [flash_bwd_mla_dq_dqv_sm100.py 第 794 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L794)

<a id="args-2520c387263e42"></a> `dQdQvGemmKernel.kernel`：`(cta_rank_in_cluster * (self.head_dim_v // 2), 0)`，`mV`。 [flash_bwd_mla_dq_dqv_sm100.py 第 776 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L776)

<a id="args-7358486d633242"></a> `offset_ragged_tensor`：`offset_tuple`，`T[index_tuple]`。 [copy_utils.py 第 401 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L401)

[返回cute.domain_offset 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
