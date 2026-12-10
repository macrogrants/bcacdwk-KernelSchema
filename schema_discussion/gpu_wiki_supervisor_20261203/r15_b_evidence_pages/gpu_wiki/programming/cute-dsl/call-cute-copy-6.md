# cute.copy · 调用时的参数与作用域（6）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-83097dd5ffa4c9"></a> `FusedAddRMSNormQuantKernel.kernel`：`copy_atom_sync`，`tXgX`，`tXrX`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L698)

<a id="args-c3686f8028b769"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`A_tiled_copy`，`tOsAinv`，`tOrAinv_cv`。 [gated_delta_net_chunked.py 第 2830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2830)

<a id="args-a31992ea6ae26a"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [gated_delta_net_chunked.py 第 2821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2821)

<a id="args-9ddc597beffc37"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`D_tiled_copy`，`tOsDinv`，`tOrDinv_cv`。 [gated_delta_net_chunked.py 第 2820 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2820)

<a id="args-3fc3553bfecb86"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`O_tiled_copy`，`tOrO_cv_cvt`，`tOsO`。 [gated_delta_net_chunked.py 第 2836 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2836)

<a id="args-030c8450dc39f6"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`A_tiled_copy`，`tOsAinv`，`tOrAinv_cv`。 [gated_delta_net_chunked.py 第 2927 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2927)

<a id="args-39a66f86701ef8"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [gated_delta_net_chunked.py 第 2918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2918)

<a id="args-b8b0f12093f42d"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`D_tiled_copy`，`tOsDinv`，`tOrDinv_cv`。 [gated_delta_net_chunked.py 第 2917 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2917)

<a id="args-8126874cb9203e"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`O_tiled_copy`，`tOrO_cv_cvt`，`tOsO`。 [gated_delta_net_chunked.py 第 2934 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2934)

<a id="args-b2007f78842928"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`A_tiled_copy`，`tOsAinv`，`tOrAinv_cv`。 [gated_delta_net_chunked.py 第 2737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2737)

<a id="args-554a9d298ce07c"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [gated_delta_net_chunked.py 第 2728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2728)

<a id="args-2043a11bcbc5e7"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`D_tiled_copy`，`tOsDinv[(None, 0), None, None]`，`tOrDinv_cv[(None, 0), None, None]`。 [gated_delta_net_chunked.py 第 2723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2723)

<a id="args-1ad69895e968de"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`O_tiled_copy`，`tOrO_cv_cvt`，`tOsO[(None, 0), None, None]`。 [gated_delta_net_chunked.py 第 2745 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2745)

<a id="args-eb1e4a86970840"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`tiled_state_r2t`，`tRT_tCrState[None, 0, sub]`，`tRT_tCtState[None, 0, sub, kv_acc_handle.index]`。 [gated_delta_net_chunked.py 第 3000 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3000)

<a id="args-62243ccf00781c"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`tiled_state_t2r`，`tTR_tCtState[None, 0, sub, kv_acc_handle.index]`，`tTR_rState[None, 0, sub]`。 [gated_delta_net_chunked.py 第 3071 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3071)

<a id="args-2ae15bca2d5617"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tiled_ainv_r2s`，`tCrAI`，`tCsAI`。 [gated_delta_net_chunked.py 第 2556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2556)

<a id="args-25be5d31b85eb4"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tiled_ainv_r2s`，`tCrAI[None, 0, sub]`，`tCsAI[None, 0, sub, ainv_handle.index]`。 [gated_delta_net_chunked.py 第 2422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2422)

<a id="args-75285fe0e24d9c"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tiled_ainv_s2r`，`tCsAI`，`tCrAI`。 [gated_delta_net_chunked.py 第 2546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2546)

<a id="args-ca6e76abccdb1e"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tiled_qk_r2s`，`tCrQK[None, 0, sub]`，`tCsQK[None, 0, sub, qk_handle.index]`。 [gated_delta_net_chunked.py 第 2460 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2460)

<a id="args-ee269d389bbda1"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tiled_shared_t2r`，`tTR_tStS[None, 0, sub, kk_handle.index]`，`tKKrKK[None, 0, sub]`。 [gated_delta_net_chunked.py 第 2410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2410)

<a id="args-874c7edc157e27"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tiled_shared_t2r`，`tTR_tStS[None, 0, sub, qk_handle.index]`，`tQKrQK[None, 0, sub]`。 [gated_delta_net_chunked.py 第 2450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2450)

<a id="args-6a54e464b8742d"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_o_r2s`，`tRS_tOrO`，`tCsO[None, None, None, o_handle.index]`。 [gated_delta_net_chunked.py 第 3559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3559)

<a id="args-27213fa4e23569"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_o_t2r`，`tTR_tOtO[None, None, None, qs_handle2.index]`，`tTR_tOrO`。 [gated_delta_net_chunked.py 第 3552 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3552)

<a id="args-3b2c7ca094e265"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_qs_r2t`，`tTR_rQS[None, sub, 0]`，`tRT_tCtQS[None, sub, 0, qs_handle.index]`。 [gated_delta_net_chunked.py 第 3487 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3487)

<a id="args-0177e2686a60ea"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_qs_t2r`，`tTR_tCtQS[None, sub, 0, qs_handle.index]`，`tTR_rQS[None, sub, 0]`。 [gated_delta_net_chunked.py 第 3478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3478)

<a id="args-a2fc25e3e00d7f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_shared_inp_r2t`，`tRT_rDv_inp[None, sub, 0]`，`tRT_tCtShared_inp[None, sub, 0, decay_v_handle.index]`。 [gated_delta_net_chunked.py 第 3535 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3535)

<a id="args-f401fb572c00b0"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_shared_inp_r2t`，`tRT_rV`，`tRT_tCtShared_inp[None, None, None, vks_handle.index]`。 [gated_delta_net_chunked.py 第 3461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3461)

<a id="args-51619579b2448f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_shared_inp_r2t`，`tTR_rNv_inp[None, sub, 0]`，`tRT_tCtShared_inp[None, sub, 0, nv_ready_handle.index]`。 [gated_delta_net_chunked.py 第 3514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3514)

<a id="args-fbb16bf9ed15bd"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_shared_t2r`，`tTR_tCtShared[None, None, None, ks_acc_handle.index]`，`tTR_rKS`。 [gated_delta_net_chunked.py 第 3451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3451)

<a id="args-d1776220298ad6"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_shared_t2r`，`tTR_tCtShared[None, sub, 0, nv_handle.index]`，`tTR_rNv[None, sub, 0]`。 [gated_delta_net_chunked.py 第 3506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3506)

<a id="args-0cf00f3036831f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_state_inp_r2t`，`tRT_rState_inp[None, 0, sub]`，`tRT_tCtState_inp[None, 0, sub, state_inp_ready_handle.index]`。 [gated_delta_net_chunked.py 第 3383 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3383)

<a id="args-9ebccaaf93f646"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_state_r2t`，`tTR_rState[None, 0, sub]`，`tRT_tCtState[None, 0, sub, kv_handle.index]`。 [gated_delta_net_chunked.py 第 3395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3395)

<a id="args-06e4f9af1976f3"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_state_t2r`，`tTR_tCtState[None, 0, sub, kv_handle.index]`，`tTR_rState[None, 0, sub]`。 [gated_delta_net_chunked.py 第 3351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3351)

<a id="args-9fbb49f1e3e53c"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tiled_v_s2r`，`tCsV[None, None, None, v_handle.index]`，`tCrV`。 [gated_delta_net_chunked.py 第 3447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3447)

<a id="args-987b96906bec9c"></a> `GatedDeltaNetChunkedKernel.epilogue_warp`：`tma_o.atom`，`tOsO[None, o_handle.index]`，`tOgO[None, 0, 0]`，`tma_desc_ptr=tensormap_manager.get_tensormap_ptr(tensormap_o_ptr, cute.AddressSpace.generic)`。 [gated_delta_net_chunked.py 第 3631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3631)

<a id="args-af3cc703fed0ce"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tiled_copy_beta_g2s`，`tBgBeta`，`tBsBeta[None, None, 0, beta_handle.index]`。 [gated_delta_net_chunked.py 第 1944 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1944)

<a id="args-7ae68094decb4a"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tiled_copy_beta_g2s`，`tBgBeta`，`tBsBeta[None, None, 0, beta_handle.index]`，`pred=tGpGate`。 [gated_delta_net_chunked.py 第 1937 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1937)

<a id="args-f2e9274b7fdab3"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tiled_copy_gate_g2r`，`tGgGate`，`tGrGate`。 [gated_delta_net_chunked.py 第 1898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1898)

<a id="args-5ccbb2d95295db"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tiled_copy_gate_g2r`，`tGgGate`，`tGrGate`，`pred=tGpGate`。 [gated_delta_net_chunked.py 第 1896 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1896)

<a id="args-51e3e467904ff1"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tiled_copy_gate_g2r`，`tGrCumprod`，`tGsCumprod[None, None, 0, gate_handle.index]`。 [gated_delta_net_chunked.py 第 1924 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1924)

<a id="args-e05bbda3eb4224"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tiled_copy_gate_g2r`，`tGrGate`，`tGsCumsumlog[None, None, 0, gate_handle.index]`。 [gated_delta_net_chunked.py 第 1921 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1921)

<a id="args-c117bb741cb629"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`tma_k.atom`，`tKgK[None, 0, 0]`，`tKsK[None, k_handle.index]`，`tma_bar_ptr=k_handle.barrier`，`tma_desc_ptr=tensormap_manager.get_tensormap_ptr(tensormap_k_ptr, cute.AddressSpace.generic)`。 [gated_delta_net_chunked.py 第 1731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1731)

<a id="args-6d3fcb4e30f01b"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`tma_q.atom`，`tQgQ[None, 0, 0]`，`tQsQ[None, q_handle.index]`，`tma_bar_ptr=q_handle.barrier`，`tma_desc_ptr=tensormap_manager.get_tensormap_ptr(tensormap_q_ptr, cute.AddressSpace.generic)`。 [gated_delta_net_chunked.py 第 1760 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1760)

<a id="args-5fb4a24c4e5ad8"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`tma_v.atom`，`tVgV[None, 0, 0]`，`tVsV[None, v_handle.index]`，`tma_bar_ptr=v_handle.barrier`，`tma_desc_ptr=tensormap_manager.get_tensormap_ptr(tensormap_v_ptr, cute.AddressSpace.generic)`。 [gated_delta_net_chunked.py 第 1789 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1789)

<a id="args-de5f7c028c37cd"></a> `GemmBase.epilogue`：`tiled_copy_aux_out_r2s`，`tiled_copy_aux_out_r2s.retile(tRS_rAuxOuts_out[i]).contiguous()`，`tRS_sAuxOut[None, None, None, epi_buffer]`。 [gemm_base.py 第 237 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L237)

<a id="args-e4244ab402fbaa"></a> `GemmBase.epilogue`：`tiled_copy_s2r`，`tSR_sC[None, None, None, c_buffer]`，`tSR_rC`。 [gemm_base.py 第 167 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L167)

<a id="args-0de27281583f6e"></a> `GemmBase.epilogue`：`tiled_copy_s2r`，`tSR_sC[None, None, None, epi_read_state.index]`，`tSR_rC`。 [gemm_base.py 第 156 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L156)

<a id="args-9e07c34e2bd975"></a> `GemmSm100.epi_load_acc_subtile`：`tiled_copy_t2r`，`tTR_tAcc[None, None, None, epi_coord]`，`tTR_rAcc`。 [gemm_sm100.py 第 1964 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1964)

<a id="args-9bffaa9a8ce640"></a> `GemmSm100.kernel`：`thr_copy_AIdx`，`tAgAIdx`，`tAsAIdx[None, None, a_prefetch_producer_state.index]`，`pred=tApAIdx_m`。 [gemm_sm100.py 第 1316 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1316)

<a id="args-49c1a611c3cf06"></a> `GemmSm100.kernel`：`thr_copy_AIdx`，`tAgAIdx[None, None, k_tile]`，`tAsAIdx[None, None, a_prefetch_producer_state.index]`。 [gemm_sm100.py 第 1332 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1332)

<a id="args-20109c6a77de33"></a> `GemmSm100.kernel`：`tiled_copy_AIdx`，`tAgAIdx[None, None, k_tile]`，`tAsAIdx[None, None, a_prefetch_producer_state.index]`，`pred=tApAIdx_k`。 [gemm_sm100.py 第 1346 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1346)

<a id="args-46993e6745f5d2"></a> `GemmSymmetricMixin.epilogue`：`tiled_copy_aux_out_r2s`，`tiled_copy_aux_out_r2s.retile(tRS_rAuxOuts_out[i]).contiguous()`，`tRS_sAuxOut[None, None, None, epi_buffer]`。 [gemm_symmetric.py 第 218 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L218)

<a id="args-50e1ce4374ec13"></a> `GemmSymmetricMixin.epilogue`：`tiled_copy_s2r`，`tSR_sC[None, None, None, c_buffer]`，`tSR_rC`。 [gemm_symmetric.py 第 152 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L152)

<a id="args-7bd2ac9bf94336"></a> `GemmSymmetricMixin.epilogue`：`tiled_copy_s2r`，`tSR_sC[None, None, None, epi_read_state.index]`，`tSR_rC`。 [gemm_symmetric.py 第 141 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L141)

<a id="args-5add399a0d173c"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_k`，`tGSgK_s[None, sm, dk]`，`tGSsK[None, kv_handle.index]`，`tma_bar_ptr=kv_handle.barrier`。 [gqa_decode.py 第 951 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L951)

<a id="args-11aa1d528d7541"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_o`，`sO_tma`，`gO_tma`。 [gqa_decode.py 第 1036 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1036)

<a id="args-eca23c334ac282"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_q`，`tBgQ_tma`，`tBsQ_tma`，`tma_bar_ptr=q_load_mbar`。 [gqa_decode.py 第 1005 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1005)

<a id="args-dd238bf1aeb221"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_v`，`tGSgV_s[None, dm, sk]`，`tGSsV[None, kv_handle.index]`，`tma_bar_ptr=kv_handle.barrier`。 [gqa_decode.py 第 965 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L965)

<a id="args-33c35868313258"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_atom_o`，`tOtO_dm`，`tOrO_dm`。 [gqa_decode.py 第 1468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1468)

<a id="args-a5e6e3ec250101"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_atom_o`，`tOtO_phase`，`tOrO_tail_s`。 [gqa_decode.py 第 1530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1530)

<a id="args-2ab62dbbd822d2"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_atom_s`，`tStS_s`，`tSrS_s`。 [gqa_decode.py 第 1269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1269)

<a id="args-4b3b4dd9e0b17e"></a> `GroupedQueryAttentionDecode.decode`：`tmem_store_atom_l`，`tSrL`，`tStL`。 [gqa_decode.py 第 1353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1353)

<a id="args-b183522be2ca16"></a> `GroupedQueryAttentionDecode.decode`：`tmem_store_atom_o`，`tOrO`，`tOtO[None, None, phase]`。 [gqa_decode.py 第 1412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1412)

<a id="args-7f76d1baed3748"></a> `GroupedQueryAttentionDecode.decode`：`tmem_store_atom_o`，`tOrO[None, 0]`，`tOtL[None, 1]`。 [gqa_decode.py 第 1413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1413)

<a id="args-fe582487c751f7"></a> `GroupedQueryAttentionDecode.decode`：`tmem_store_atom_o`，`tOrO_dm`，`tOtO_dm`。 [gqa_decode.py 第 1470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1470)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
