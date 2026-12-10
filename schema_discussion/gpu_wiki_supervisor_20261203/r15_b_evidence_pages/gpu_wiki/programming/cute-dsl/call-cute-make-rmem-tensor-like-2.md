# cute.make_rmem_tensor_like · 调用时的参数与作用域（2）

按参照布局在寄存器构造工作 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e0767a903335e1"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`tOrO`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5356 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5356)

<a id="args-67d2c73e9d3319"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`tOrO_f16`。 [kda_fully_fused_sm100_wip.py 第 5374 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5374)

<a id="args-938ddf4ee3df3b"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`tOrO_cv_half`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5099 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5099)

<a id="args-ce182292e24de5"></a> `KDAChunkwise.kernel`：`src=tTR_rAcc_pv`，`dtype=self.v_dtype`。 [kda_fully_fused_sm100_wip.py 第 2085 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2085)

<a id="args-a5b3d1984283c4"></a> `KDAChunkwise.kernel`：`src=tTR_rKK`，`dtype=inverse_type`。 [kda_fully_fused_sm100_wip.py 第 2043 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2043)

<a id="args-9e7c3c10762c1b"></a> `KDAChunkwise.kernel`：`src=tTR_rS`，`dtype=self.q_dtype`。 [kda_fully_fused_sm100_wip.py 第 2067 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2067)

<a id="args-27c1f12f8ca050"></a> `KDAChunkwise.load_row_mat8x8`：`row_tensor`，`cutlass.Float32`。 [kda_fully_fused_sm100_wip.py 第 4958 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4958)

<a id="args-0b93291f43445e"></a> `KDAChunkwise.make_op_a_from_acc_rmem_16x8x8`：`acc_tensor`，`dtype=ab_dtype`。 [kda_fully_fused_sm100_wip.py 第 4988 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4988)

<a id="args-aad893c5a94d18"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`tXrX_s2r`，`cutlass.Float32`。 [kda_fully_fused_sm100_wip.py 第 4875 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4875)

<a id="args-0331af8ae81032"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`tXsX_s2r`，`sM.element_type`。 [kda_fully_fused_sm100_wip.py 第 4860 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4860)

<a id="args-4986326da99053"></a> `KDAChunkwise.store_row_mat8x8`：`row`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 4971 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4971)

<a id="args-a540fa046aa6da"></a> `LinearAttentionChunkwise.kernel`：`src=tTR_rS`，`dtype=self.q_dtype`。 [linear_attn_sm100.py 第 1235 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1235)

<a id="args-289a8a40b2df7e"></a> `LinearAttentionChunkwiseDecay.kernel`：`src=tTR_rS`，`dtype=self.q_dtype`。 [lightning_attn_sm100.py 第 1570 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1570)

<a id="args-4bc3670aff6806"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`tOrO_cv`，`dtype`。 [inv.py 第 427 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L427)

<a id="args-5b13795c649161"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`tOrO`，`dtype`。 [inv.py 第 549 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L549)

<a id="args-39325d646dadb8"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`tOrO_f16`。 [inv.py 第 567 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L567)

<a id="args-937a753b0ef12e"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`tOrO_cv_half`，`mat.element_type`。 [inv.py 第 299 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L299)

<a id="args-5ebfeed0153f72"></a> `MatrixInverse64x64.load_row_mat8x8`：`row_tensor`，`cutlass.Float32`。 [inv.py 第 182 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L182)

<a id="args-916df8a5dfafaa"></a> `MatrixInverse64x64.make_op_a_from_acc_rmem_16x8x8`：`acc_tensor`，`dtype=ab_dtype`。 [inv.py 第 114 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L114)

<a id="args-28a11f7137c944"></a> `MatrixInverse64x64.store_row_mat8x8`：`row`，`mat.element_type`。 [inv.py 第 193 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L193)

<a id="args-6a21fca597660e"></a> `RMSNorm.kernel`：`t`。 [rmsnorm.py 第 215 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L215)

<a id="args-1b7507068b41e7"></a> `RMSNorm.kernel`：`tXgB`。 [rmsnorm.py 第 214 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L214)

<a id="args-b908afa2385dd4"></a> `RMSNorm.kernel`：`tXgRes`。 [rmsnorm.py 第 217 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L217)

<a id="args-f196ed4fccb235"></a> `RMSNorm.kernel`：`tXgResO`。 [rmsnorm.py 第 251 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L251)

<a id="args-a5a0cbc2dde913"></a> `RMSNorm.kernel`：`tXgW`。 [rmsnorm.py 第 213 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L213)

<a id="args-c72c6d6c385767"></a> `RMSNorm.kernel`：`tXrX`，`Float32`。 [rmsnorm.py 第 293 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L293)

<a id="args-c9db0148b622c8"></a> `RMSNormBackward.kernel`：`tXgW`。 [rmsnorm.py 第 817 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L817)

<a id="args-ecd82ba7b2d890"></a> `RMSNormBackward.kernel`：`tXgdB`，`Float32`。 [rmsnorm.py 第 804 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L804)

<a id="args-845dd17776e9db"></a> `RMSNormBackward.kernel`：`tXgdResO[None, None, None, 0]`。 [rmsnorm.py 第 781 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L781)

<a id="args-78ce7dd6fb81ab"></a> `RMSNormBackward.kernel`：`tXgdRes[None, None, None, 0]`。 [rmsnorm.py 第 784 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L784)

<a id="args-8e57ede6ef70d4"></a> `RMSNormBackward.kernel`：`tXgdW`，`Float32`。 [rmsnorm.py 第 800 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L800)

<a id="args-2c8ae92761c946"></a> `RMSNormBackward.kernel`：`tXrdB`。 [rmsnorm.py 第 1103 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1103)

<a id="args-b8325197239446"></a> `RMSNormBackward.kernel`：`tXrdW`。 [rmsnorm.py 第 1082 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1082)

<a id="args-91e8218eab9699"></a> `RMSNormBackward.kernel`：`thr[None, None, None, 0]`。 [rmsnorm.py 第 777 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L777)

<a id="args-99549f64bc5a93"></a> `RmsFinalReduce.kernel`：`tXgX`。 [rms_final_reduce.py 第 93 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L93)

<a id="args-e1c6573a082b16"></a> `RotaryKernel.kernel`：`tCSgCos`。 [rotary.py 第 204 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L204)

<a id="args-2a538c0358ae3f"></a> `RotaryKernel.kernel`：`tCSgSin`。 [rotary.py 第 205 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L205)

<a id="args-bc239d286f0457"></a> `RotaryKernel.kernel`：`tXgX`。 [rotary.py 第 206 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L206)

<a id="args-6710d3a9462f25"></a> `SM90.make_acc_into_op`：`SM90.convert_c_layout_to_a_layout(acc.layout, tiled_mma.tv_layout_A.shape[1])`，`dtype`。 [helpers.py 第 350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L350)

<a id="args-545208cb07e043"></a> `Softmax.kernel`：`thr`。 [softmax.py 第 119 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L119)

<a id="args-c6dc44bc338186"></a> `SoftmaxBackward.kernel`：`thr`。 [softmax.py 第 314 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L314)

<a id="args-d4447c9a6cf4d3"></a> `TF32.convert_fp32_to_tf32_residual`：`tensor`，`cutlass.Float32`。 [helpers.py 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L67)

<a id="args-f4e0784e88c13f"></a> `TopK.kernel`：`tXgX`。 [topk.py 第 100 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L100)

<a id="args-8b5525bf96bf26"></a> `TopKBackward.kernel`：`tXgI`。 [topk.py 第 377 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L377)

<a id="args-93820f40b0a150"></a> `TopKBackward.kernel`：`tXgV`。 [topk.py 第 376 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L376)

<a id="args-84ef4443ecb61c"></a> `TopKBackward.kernel`：`tXgdV`。 [topk.py 第 375 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L375)

<a id="args-7251f3a28f9745"></a> `TopKBackward.kernel`：`tXgdX`。 [topk.py 第 386 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L386)

<a id="args-4f4db4d5b82fbd"></a> `_make_to._to`：`self`，`dtype`，`loc=loc`，`ip=ip`。 [cute_tensor.py 第 39 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor.py#L39)

<a id="args-654db233bf462e"></a> `fill_oob`：`tXsX[(None, 0), None, 0]`。 [utils.py 第 111 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L111)

<a id="args-9237577ba07fdd"></a> `get_cute_packed_mask_aux_vec._mod`：`packed_chunk`。 [mask_mod_definitions.py 第 679 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L679)

<a id="args-0547ef19e6f832"></a> `load_s2r`：`src`，`src.element_type`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 164 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L164)

<a id="args-2432059ff2b831"></a> `load_tensor_as_a`：`tArSrc`，`dst_dtype`。 [helpers.py 第 206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L206)

<a id="args-66443ec4dccfc3"></a> `load_tensor_as_c`：`tCrSrc`，`dst_dtype`。 [helpers.py 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L172)

<a id="args-3d6e0c82fcdbdc"></a> `sr_cvt_copy`：`src`，`dst.element_type`。 [copy_utils.py 第 154 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L154)

[返回cute.make_rmem_tensor_like 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
