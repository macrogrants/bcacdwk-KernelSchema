# cute.arch.shuffle_sync_bfly · 调用时的参数与作用域（2）

用与 lane id 异或的索引交换 warp 寄存器值。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4c3c435313f166"></a> `gdn_verify_kernel_mtp`：`o7`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 836 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L836)

<a id="args-e2fcb031a31e3c"></a> `gdn_verify_kernel_mtp`：`s0`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L615)

<a id="args-fb7e83a9389627"></a> `gdn_verify_kernel_mtp`：`s1`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L618)

<a id="args-9ef0eb17ecd414"></a> `gdn_verify_kernel_mtp`：`s2`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L621)

<a id="args-8ad6fe9617eba8"></a> `gdn_verify_kernel_mtp`：`s3`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L624)

<a id="args-37e93c9d1a5aa2"></a> `gdn_verify_kernel_mtp`：`s4`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 627 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L627)

<a id="args-3c7a75c57b2c7c"></a> `gdn_verify_kernel_mtp`：`s5`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 630 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L630)

<a id="args-fc7cbe4aada6bc"></a> `gdn_verify_kernel_mtp`：`s6`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 633 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L633)

<a id="args-4a52fc68716e79"></a> `gdn_verify_kernel_mtp`：`s7`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L636)

<a id="args-a30288a1bf9952"></a> `gdn_verify_kernel_mtp`：`sum_hk_a`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1049 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1049)

<a id="args-44cf1cba2fb39d"></a> `gdn_verify_kernel_mtp`：`sum_hk_b`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1052 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1052)

<a id="args-680255906ce3ce"></a> `gdn_verify_kernel_mtp`：`sum_hk_c`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1055 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1055)

<a id="args-a7c19d28aa9874"></a> `gdn_verify_kernel_mtp`：`sum_hk_d`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1058 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1058)

<a id="args-3a787d33c767be"></a> `gdn_verify_kernel_mtp`：`sum_hq_a`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1202)

<a id="args-c1fad502c8a2ca"></a> `gdn_verify_kernel_mtp`：`sum_hq_b`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1205)

<a id="args-59f07761f332b2"></a> `gdn_verify_kernel_mtp`：`sum_hq_c`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1208)

<a id="args-d7e8a68fd0999c"></a> `gdn_verify_kernel_mtp`：`sum_hq_d`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1211)

<a id="args-e39e98ea9b5612"></a> `gdn_verify_kernel_mtp`：`sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L392)

<a id="args-63490c362c0caf"></a> `gdn_verify_kernel_mtp`：`sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L389)

<a id="args-0b0f374163d0fe"></a> `gdn_verify_kernel_mtp_inline`：`sum_hk_a`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1889 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1889)

<a id="args-e54dfe02e712bf"></a> `gdn_verify_kernel_mtp_inline`：`sum_hk_b`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1892)

<a id="args-eadc0e69c6d139"></a> `gdn_verify_kernel_mtp_inline`：`sum_hk_c`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1895 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1895)

<a id="args-f865e9392d0459"></a> `gdn_verify_kernel_mtp_inline`：`sum_hk_d`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1898)

<a id="args-57e2b1d0a3a6c3"></a> `gdn_verify_kernel_mtp_inline`：`sum_hq_a`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 2042 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2042)

<a id="args-84c029ae6e9844"></a> `gdn_verify_kernel_mtp_inline`：`sum_hq_b`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 2045 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2045)

<a id="args-8a71715b49312b"></a> `gdn_verify_kernel_mtp_inline`：`sum_hq_c`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 2048 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2048)

<a id="args-7135e03c29cc40"></a> `gdn_verify_kernel_mtp_inline`：`sum_hq_d`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 2051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2051)

<a id="args-d5689226db45b5"></a> `gdn_verify_kernel_mtp_inline`：`sum_sq_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 1901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1901)

<a id="args-c29fc1b5d302bc"></a> `gdn_verify_kernel_mtp_inline`：`sum_sq_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_mtp.py 第 2054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2054)

<a id="args-1a01c345187589"></a> `gdn_wide_vec_kernel`：`o0`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1510)

<a id="args-79214e2f686145"></a> `gdn_wide_vec_kernel`：`o1`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1513 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1513)

<a id="args-3b44a5c38ebfc2"></a> `gdn_wide_vec_kernel`：`o2`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1516)

<a id="args-fc6328f93cb083"></a> `gdn_wide_vec_kernel`：`o3`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1519)

<a id="args-092dd01bee3825"></a> `gdn_wide_vec_kernel`：`s0`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1426)

<a id="args-24a2e9690b2004"></a> `gdn_wide_vec_kernel`：`s1`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1429)

<a id="args-4960ec17b3b796"></a> `gdn_wide_vec_kernel`：`s2`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1432 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1432)

<a id="args-7af39dfba85f72"></a> `gdn_wide_vec_kernel`：`s3`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1435)

<a id="args-917b8b017b6417"></a> `gdn_wide_vec_kernel`：`sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1132)

<a id="args-c2f28cbdd93442"></a> `gdn_wide_vec_kernel`：`sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 1144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1144)

<a id="args-42af8e87d14d34"></a> `gdn_wide_vec_kernel_t1`：`kq_partial`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2127 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2127)

<a id="args-bf2ec49b8e293d"></a> `gdn_wide_vec_kernel_t1`：`o0`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2337)

<a id="args-f94c772a3f7248"></a> `gdn_wide_vec_kernel_t1`：`o1`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2340)

<a id="args-d809c78b96e745"></a> `gdn_wide_vec_kernel_t1`：`o2`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2343)

<a id="args-ac231f36c70e4c"></a> `gdn_wide_vec_kernel_t1`：`o3`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2346)

<a id="args-63fbe30b7fd1d3"></a> `gdn_wide_vec_kernel_t1`：`s0`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2262)

<a id="args-d79c9dc08df844"></a> `gdn_wide_vec_kernel_t1`：`s1`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2265)

<a id="args-548e6139ac888b"></a> `gdn_wide_vec_kernel_t1`：`s2`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2268)

<a id="args-1772f3a6c9ac31"></a> `gdn_wide_vec_kernel_t1`：`s3`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2271 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2271)

<a id="args-8b82efa36712a3"></a> `gdn_wide_vec_kernel_t1`：`sum_k`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2105)

<a id="args-8a5d8d0f2da246"></a> `gdn_wide_vec_kernel_t1`：`sum_q`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [gdn_decode_bf16_state.py 第 2102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2102)

<a id="args-77f67d8db36de1"></a> `la_decode_kernel_big_batch_pretranspose`：`sum_hq`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [la_decode.py 第 389 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L389)

<a id="args-1e47abd9ced60a"></a> `la_decode_kernel_small_batch_pretranspose`：`sum_hq`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`。 [la_decode.py 第 225 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L225)

<a id="args-9b5ae4b10496f2"></a> `normalize_and_store_qk_to_smem`：`k_sum_sq`，`offset=1 << i`，`mask=4294967295`。 [recurrent_kda.py 第 502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L502)

<a id="args-93714003452f8a"></a> `normalize_and_store_qk_to_smem`：`q_sum_sq`，`offset=1 << i`，`mask=4294967295`。 [recurrent_kda.py 第 499 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L499)

<a id="args-cc8a070a9949c2"></a> `shuffle_xor_f32`：`val`，`offset=offset`。 [quantization_cute_dsl_utils.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L501)

<a id="args-688b3a7ff49b79"></a> `sum_swap_shuffle`：`X[v]`，`offset=(1 << i) * subwarp_size`。 [reduce.py 第 323 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L323)

<a id="args-0d53bbfa3105e4"></a> `sum_swap_shuffle`：`frg_A[v]`，`offset=m * subwarp_size`。 [reduce.py 第 339 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L339)

<a id="args-28ac303863507e"></a> `warp_reduce`：`val`，`offset=1 << i`。 [utils.py 第 410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L410)

<a id="args-2b29172e0aa9b7"></a> `warp_reduction`：`val`，`offset=offset`，`mask=-1`，`mask_and_clamp=31`，`loc=loc`，`ip=ip`。 [utils.py 第 853 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L853)

[返回cute.arch.shuffle_sync_bfly 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
