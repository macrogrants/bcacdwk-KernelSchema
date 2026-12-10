# cute.autovec_copy · 调用时的参数与作用域（2）

根据两侧视图可证明的连续性和对齐选择向量搬运。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2037dc4be41caf"></a> `RMSNorm.kernel`：`tXsRes`，`tXrRes`。 [rmsnorm.py 第 248 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L248)

<a id="args-26fdd82e18468f"></a> `RMSNorm.kernel`：`tXsX`，`tXrX`。 [rmsnorm.py 第 245 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L245)

<a id="args-2ac3fcdb9b0099"></a> `RMSNormBackward.kernel`：`tXrdB`，`tXsdB`。 [rmsnorm.py 第 1099 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1099)

<a id="args-5ad1ea83e95df0"></a> `RMSNormBackward.kernel`：`tXrdW`，`tXsdW`。 [rmsnorm.py 第 1078 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1078)

<a id="args-8baf59a5ac7b15"></a> `RMSNormBackward.kernel`：`tXsX[None, None, None, smem_stage]`，`tXrX`。 [rmsnorm.py 第 994 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L994)

<a id="args-4d0f5f9361bc20"></a> `RMSNormBackward.kernel`：`tXsdB_other`，`tXrdB_other`。 [rmsnorm.py 第 1107 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1107)

<a id="args-01a0424aaecf94"></a> `RMSNormBackward.kernel`：`tXsdO[None, None, None, smem_stage]`，`tXrdO`。 [rmsnorm.py 第 996 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L996)

<a id="args-e6fb6616ba9df3"></a> `RMSNormBackward.kernel`：`tXsdW_other`，`tXrdW_other`。 [rmsnorm.py 第 1086 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1086)

<a id="args-fecffdf4d64c90"></a> `RMSNormFP4QuantKernel.kernel`：`tXsX`，`tXrX`。 [rmsnorm_fp4quant.py 第 454 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L454)

<a id="args-90b0b25e743ba2"></a> `RMSNormKernel.kernel`：`tXsX`，`tXrX`。 [rmsnorm.py 第 374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L374)

<a id="args-f7c64e5ea59772"></a> `RMSNormQuantKernel.kernel`：`tXsX`，`tXrX`。 [rmsnorm.py 第 921 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L921)

<a id="args-be88aad6f8a291"></a> `RotaryKernel.kernel`：`tCrX0`，`tCsX0[None, None, None, h]`。 [rotary.py 第 260 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L260)

<a id="args-5c600ed0a8bc24"></a> `RotaryKernel.kernel`：`tCrX0[None, None, k]`，`tCsX0[None, None, k, h]`。 [rotary.py 第 264 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L264)

<a id="args-5e1016a4823cb2"></a> `RotaryKernel.kernel`：`tCrX1`，`tCsX1[None, None, None, h]`。 [rotary.py 第 265 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L265)

<a id="args-0dc68b1d423f02"></a> `Softmax.kernel`：`tXsX`，`tXrX`。 [softmax.py 第 141 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L141)

<a id="args-8bebee9426a063"></a> `SoftmaxBackward.kernel`：`tYsY`，`tYrY`。 [softmax.py 第 334 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L334)

<a id="args-64d55710705b5d"></a> `SoftmaxBackward.kernel`：`tdYsdY`，`tdYrdY`。 [softmax.py 第 333 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L333)

<a id="args-a08dc8dd27884b"></a> `TopK.kernel`：`topk_indices[None, i]`，`mIndices_store[None, col]`。 [topk.py 第 214 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L214)

<a id="args-2a78a3bd0e19fb"></a> `TopK.kernel`：`topk_vals_out[None, i]`，`mValues_store[None, col]`。 [topk.py 第 213 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L213)

<a id="args-903e141cd7b873"></a> `TopKBackward.kernel`：`tXsdX`，`tXrdX`。 [topk.py 第 437 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L437)

<a id="args-f785f459af762a"></a> `VecLoad.begin_loop`：`cute.filter_zeros(tDsV_cur)`，`cute.filter_zeros(tDrV)`。 [epi_ops.py 第 390 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L390)

<a id="args-68a51f14de5107"></a> `_make_contiguous._contiguous`：`self`，`dst`，`loc=loc`，`ip=ip`。 [cute_tensor.py 第 50 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor.py#L50)

<a id="args-ad23be4a8cc107"></a> `contiguous`：`src`，`dst`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 172 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L172)

<a id="args-5bd39c31803636"></a> `exchange`：`cute.composition(vals, (ept,))`，`sX_store`。 [hadamard.py 第 587 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L587)

<a id="args-770af700d82b3e"></a> `fill_oob`：`tXrX_fill`，`tXsX[(None, rest_v), None, rest_k]`。 [utils.py 第 117 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L117)

<a id="args-8d7b56abbd15c8"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`hta`，`r_hb4_0`。 [gdn_decode_bf16_state.py 第 419 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L419)

<a id="args-ac63f6e94a1335"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`htb`，`r_hb4_1`。 [gdn_decode_bf16_state.py 第 420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L420)

<a id="args-34146d58ddc44f"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`htc`，`r_hb4_2`。 [gdn_decode_bf16_state.py 第 421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L421)

<a id="args-cf7d06907e070e"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`htd`，`r_hb4_3`。 [gdn_decode_bf16_state.py 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L422)

<a id="args-bff84d1d42266e"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`k_tile_pre`，`r_k_bf16`。 [gdn_decode_bf16_state.py 第 298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L298)

<a id="args-94fd55793cc8db"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`k_tile_t`，`r_k_bf16`。 [gdn_decode_bf16_state.py 第 485 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L485)

<a id="args-bb679333876d0b"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`q_tile_pre`，`r_q_bf16`。 [gdn_decode_bf16_state.py 第 294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L294)

<a id="args-9a0b3ec90170e2"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`q_tile_t`，`r_q_bf16`。 [gdn_decode_bf16_state.py 第 484 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L484)

<a id="args-4ba1bb61531db2"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_0`，`hta_w`。 [gdn_decode_bf16_state.py 第 845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L845)

<a id="args-78963375df8540"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_0`，`ita`。 [gdn_decode_bf16_state.py 第 760 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L760)

<a id="args-89cbd240540f1a"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_1`，`htb_w`。 [gdn_decode_bf16_state.py 第 846 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L846)

<a id="args-a650b61f4b2594"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_1`，`itb`。 [gdn_decode_bf16_state.py 第 761 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L761)

<a id="args-524be847555a63"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_2`，`htc_w`。 [gdn_decode_bf16_state.py 第 847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L847)

<a id="args-80e3ccc83728d0"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_2`，`itc`。 [gdn_decode_bf16_state.py 第 762 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L762)

<a id="args-38297548440840"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_3`，`htd_w`。 [gdn_decode_bf16_state.py 第 848 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L848)

<a id="args-a75a2edd1d59bc"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_hb4_3`，`itd`。 [gdn_decode_bf16_state.py 第 763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L763)

<a id="args-fd7527c0a7499b"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`r_o4_bf16`，`ot4_slice`。 [gdn_decode_bf16_state.py 第 827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L827)

<a id="args-789f36a5bd5805"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sK_tile`，`r_k`。 [gdn_decode_bf16_state.py 第 448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L448)

<a id="args-b487dddb14bd93"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sQ_tile`，`r_q`。 [gdn_decode_bf16_state.py 第 447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L447)

<a id="args-fdda104b2dfe69"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`vt4_slice`，`r_v4_bf16`。 [gdn_decode_bf16_state.py 第 608 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L608)

<a id="args-1477f11ee9f79f"></a> `gdn_decode_kernel_big_batch_pretranspose`：`k_tile`，`r_k_bf16`。 [gdn_decode_pretranspose.py 第 508 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L508)

<a id="args-b367723f621c02"></a> `gdn_decode_kernel_big_batch_pretranspose`：`q_tile`，`r_q_bf16`。 [gdn_decode_pretranspose.py 第 507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L507)

<a id="args-a0a86808fae054"></a> `gdn_decode_kernel_big_batch_pretranspose`：`r_h`，`gDst_tile`。 [gdn_decode_pretranspose.py 第 648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L648)

<a id="args-2235c69ddab8dc"></a> `gdn_decode_kernel_big_batch_pretranspose`：`sData_tile`，`r_h`。 [gdn_decode_pretranspose.py 第 616 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L616)

<a id="args-a554be4b805845"></a> `gdn_decode_kernel_big_batch_pretranspose`：`v_tile`，`r_v_bf16`。 [gdn_decode_pretranspose.py 第 517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L517)

<a id="args-1fd5e131e5706d"></a> `gdn_decode_kernel_small_batch_pretranspose`：`k_tile`，`r_k_bf16`。 [gdn_decode_pretranspose.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L196)

<a id="args-4f04b4d08fc748"></a> `gdn_decode_kernel_small_batch_pretranspose`：`q_tile`，`r_q_bf16`。 [gdn_decode_pretranspose.py 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L195)

<a id="args-d9b0121e3bc71c"></a> `gdn_decode_kernel_small_batch_pretranspose`：`r_h`，`gDst_tile`。 [gdn_decode_pretranspose.py 第 337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L337)

<a id="args-adef92faa25b32"></a> `gdn_decode_kernel_small_batch_pretranspose`：`sData_tile`，`r_h`。 [gdn_decode_pretranspose.py 第 305 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L305)

<a id="args-cdfcfdc361a76d"></a> `gdn_decode_kernel_small_batch_pretranspose`：`v_tile`，`r_v_bf16`。 [gdn_decode_pretranspose.py 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L205)

<a id="args-854ac28ea4e305"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (0, None))`，`fla_t0`。 [gdn_decode_mtp.py 第 751 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L751)

<a id="args-900d502b9e2e24"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (0, None))`，`fla_t_a`。 [gdn_decode_mtp.py 第 1282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1282)

<a id="args-d0ad144173052f"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (0, None))`，`h_tile_out_a`。 [gdn_decode_mtp.py 第 1313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1313)

<a id="args-efcc1118e436a8"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (0, None))`，`ht_o0`。 [gdn_decode_mtp.py 第 872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L872)

<a id="args-73ec07aead55ef"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (0, None))`，`inter_tile_a`。 [gdn_decode_mtp.py 第 1246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1246)

<a id="args-d8ecd57fd4754d"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (0, None))`，`it0`。 [gdn_decode_mtp.py 第 688 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L688)

<a id="args-3d0fee167e5cd3"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (1, None))`，`fla_t1`。 [gdn_decode_mtp.py 第 757 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L757)

<a id="args-e7b69d022eabd7"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (1, None))`，`fla_t_b`。 [gdn_decode_mtp.py 第 1288 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1288)

<a id="args-76d43fad291873"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (1, None))`，`h_tile_out_b`。 [gdn_decode_mtp.py 第 1319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1319)

<a id="args-496db00d029c21"></a> `gdn_verify_kernel_mtp`：`cute.slice_(r_h, (1, None))`，`ht_o1`。 [gdn_decode_mtp.py 第 878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L878)

[返回cute.autovec_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
