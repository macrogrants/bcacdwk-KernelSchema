# cute.arch.shuffle_sync_bfly · 调用时的参数与作用域（1）

用与 lane id 异或的索引交换 warp 寄存器值。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8bac9dd1ffa77e"></a> `RowVecReduce.end_loop`：`tDrReduce_n[n]`，`offset=cute.crd2idx((reduction_rows, 0), lane_layout_MN)`。 [epi_ops.py 第 1043 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1043)

<a id="args-a49d3ea04e5642"></a> `_define_kernels.kda_kernel_large_batch`：`local_sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 909 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L909)

<a id="args-b1f8c0c10b341c"></a> `_define_kernels.kda_kernel_large_batch`：`local_sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 908 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L908)

<a id="args-5b72acde6b36d1"></a> `_define_kernels.kda_kernel_large_batch`：`sum_hk`，`offset=offset * V_PER_WARP`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 962 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L962)

<a id="args-c46e37018cbaa1"></a> `_define_kernels.kda_kernel_large_batch`：`sum_hq`，`offset=offset * V_PER_WARP`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 982 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L982)

<a id="args-e59a66695c6ab5"></a> `_define_kernels.kda_kernel_large_batch`：`sum_k_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 894 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L894)

<a id="args-4de47df1931592"></a> `_define_kernels.kda_kernel_large_batch`：`sum_q_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 893 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L893)

<a id="args-68bfb5f466e95f"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`local_sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 1124 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1124)

<a id="args-65267d6ef7b4ac"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`local_sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 1123 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1123)

<a id="args-9034c0a574561f"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`sum_hk`，`offset=offset * V_PER_WARP`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 1177 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1177)

<a id="args-08ae5e9c028701"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`sum_hq`，`offset=offset * V_PER_WARP`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 1197 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1197)

<a id="args-47056d4b916eab"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`sum_k_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 1109 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1109)

<a id="args-b450600cbe54d5"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`sum_q_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 1108 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1108)

<a id="args-809619c1d21385"></a> `_define_kernels.kda_kernel_small_batch`：`sum_hk`，`offset=offset * V_PER_WARP_SMALL`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 507 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L507)

<a id="args-cc0cfc796017ef"></a> `_define_kernels.kda_kernel_small_batch`：`sum_hq`，`offset=offset * V_PER_WARP_SMALL`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 527 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L527)

<a id="args-8cddea820354b9"></a> `_define_kernels.kda_kernel_small_batch`：`sum_k_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 397 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L397)

<a id="args-3649aa9e19bdac"></a> `_define_kernels.kda_kernel_small_batch`：`sum_q_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 396 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L396)

<a id="args-13c2bca62c7aec"></a> `_define_kernels.kda_kernel_small_batch_varlen`：`sum_hk`，`offset=offset * V_PER_WARP_SMALL`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 746 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L746)

<a id="args-fe97f6529c5fd1"></a> `_define_kernels.kda_kernel_small_batch_varlen`：`sum_hq`，`offset=offset * V_PER_WARP_SMALL`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 766 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L766)

<a id="args-72a9950a0ccfe0"></a> `_define_kernels.kda_kernel_small_batch_varlen`：`sum_k_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 671 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L671)

<a id="args-5c50f6cd4f4dda"></a> `_define_kernels.kda_kernel_small_batch_varlen`：`sum_q_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [kda_decode.py 第 670 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L670)

<a id="args-aaed3ba70be717"></a> `_hadamard_warp`：`vals[i]`，`offset=offset`。 [hadamard.py 第 550 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L550)

<a id="args-c65d9b811b70df"></a> `bitonic_topk`：`topk_vals[v]`，`offset=1 << i`。 [bitonic_sort.py 第 126 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L126)

<a id="args-08d8083c2b2377"></a> `frag_layout_swizzle_16b_to_8b`：`x`，`offset=1`。 [moe_w4a16_fp4_helpers.py 第 2476 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2476)

<a id="args-a70a9168f43c39"></a> `frag_layout_swizzle_16b_to_8b`：`x`，`offset=2`。 [moe_w4a16_fp4_helpers.py 第 2478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2478)

<a id="args-b3ad8f3328228f"></a> `frag_layout_swizzle_16b_to_8b_trans`：`x`，`offset=16`。 [moe_w4a16_fp4_helpers.py 第 2489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2489)

<a id="args-bc4a448a264ed3"></a> `frag_layout_swizzle_16b_to_8b_trans`：`x`，`offset=4`。 [moe_w4a16_fp4_helpers.py 第 2485 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2485)

<a id="args-763deaadc382c5"></a> `frag_layout_swizzle_16b_to_8b_trans`：`x`，`offset=8`。 [moe_w4a16_fp4_helpers.py 第 2487 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2487)

<a id="args-00725065dd5d26"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`oa`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L804)

<a id="args-f476f0b20943bd"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`ob`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 807 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L807)

<a id="args-27b24bb44c3b2f"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`oc`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 810 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L810)

<a id="args-a6d707cef28389"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`od`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 813 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L813)

<a id="args-d53683b8b6e0c7"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sa`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L592)

<a id="args-5c935d9d5146a6"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sb`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L595)

<a id="args-4116a12f2914c4"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sc`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 598 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L598)

<a id="args-c50d82d6e83389"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sd`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 601 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L601)

<a id="args-2c15bafca0f841"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L311)

<a id="args-7ca6b14d06fb56"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 323 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L323)

<a id="args-36d73763529b87"></a> `gdn_decode_kernel_big_batch_nontranspose`：`local_sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L425)

<a id="args-b9d3a52121c916"></a> `gdn_decode_kernel_big_batch_nontranspose`：`local_sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L422)

<a id="args-2f1296bb1c61dd"></a> `gdn_decode_kernel_big_batch_nontranspose`：`sum_hk`，`offset=offset * V_PER_WARP_NT`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L473)

<a id="args-b3763c2db4ad30"></a> `gdn_decode_kernel_big_batch_nontranspose`：`sum_hq`，`offset=offset * V_PER_WARP_NT`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 492 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L492)

<a id="args-e7bbecbe0789a0"></a> `gdn_decode_kernel_big_batch_nontranspose`：`sum_k_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L404)

<a id="args-4c9b1549c7f0ef"></a> `gdn_decode_kernel_big_batch_nontranspose`：`sum_q_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L401)

<a id="args-524ed4e56ca5ae"></a> `gdn_decode_kernel_big_batch_pretranspose`：`sum_hk`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L623)

<a id="args-7f509e7307ea61"></a> `gdn_decode_kernel_big_batch_pretranspose`：`sum_hq`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L651)

<a id="args-7c46190760a1da"></a> `gdn_decode_kernel_big_batch_pretranspose`：`sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L569)

<a id="args-70cb957cbdeef1"></a> `gdn_decode_kernel_big_batch_pretranspose`：`sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L566)

<a id="args-ab52c29562ca1d"></a> `gdn_decode_kernel_small_batch_nontranspose`：`local_sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L195)

<a id="args-8ec7698eb1035f"></a> `gdn_decode_kernel_small_batch_nontranspose`：`local_sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L192)

<a id="args-eb8f14372f477b"></a> `gdn_decode_kernel_small_batch_nontranspose`：`sum_hk`，`offset=offset * V_PER_WARP_SMALL`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L245)

<a id="args-fb409edd0aecce"></a> `gdn_decode_kernel_small_batch_nontranspose`：`sum_hq`，`offset=offset * V_PER_WARP_SMALL`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 267 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L267)

<a id="args-f517dc1502efa1"></a> `gdn_decode_kernel_small_batch_nontranspose`：`sum_k_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L174)

<a id="args-1638675dc71725"></a> `gdn_decode_kernel_small_batch_nontranspose`：`sum_q_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_nontranspose.py 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L171)

<a id="args-073119bb479f74"></a> `gdn_decode_kernel_small_batch_pretranspose`：`sum_hk`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 312 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L312)

<a id="args-417fbe6b6168a4"></a> `gdn_decode_kernel_small_batch_pretranspose`：`sum_hq`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L340)

<a id="args-7e2be1c5ea243a"></a> `gdn_decode_kernel_small_batch_pretranspose`：`sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L257)

<a id="args-4fa5540f0e53f9"></a> `gdn_decode_kernel_small_batch_pretranspose`：`sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_pretranspose.py 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L254)

<a id="args-25f67c99330b3a"></a> `gdn_verify_kernel_mtp`：`o0`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 815 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L815)

<a id="args-969938b026c386"></a> `gdn_verify_kernel_mtp`：`o1`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L818)

<a id="args-562fe20ee56bbc"></a> `gdn_verify_kernel_mtp`：`o2`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L821)

<a id="args-47a019c2fb0c3b"></a> `gdn_verify_kernel_mtp`：`o3`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L824)

<a id="args-299f4008278590"></a> `gdn_verify_kernel_mtp`：`o4`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L827)

<a id="args-d233228846e387"></a> `gdn_verify_kernel_mtp`：`o5`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L830)

<a id="args-a57ae41b3913b4"></a> `gdn_verify_kernel_mtp`：`o6`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 833 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L833)

[返回cute.arch.shuffle_sync_bfly 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
