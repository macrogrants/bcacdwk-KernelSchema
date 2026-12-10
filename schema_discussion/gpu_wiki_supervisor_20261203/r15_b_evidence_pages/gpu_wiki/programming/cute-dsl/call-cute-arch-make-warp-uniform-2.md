# cute.arch.make_warp_uniform · 调用时的参数与作用域（2）

将值以 warp 一致形式供后续运算使用。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-14a09023950b66"></a> `FlashAttentionBackwardSm100.compute_loop`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_sm100.py 第 2950 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2950)

<a id="args-9b54288ee2048a"></a> `FlashAttentionBackwardSm100.compute_loop`：`cute.arch.warp_idx()`。 [flash_bwd_sm100.py 第 2883 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2883)

<a id="args-305067e09d2d9c"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_sm100.py 第 3476 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3476)

<a id="args-9b669b0701d99e"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`cute.arch.warp_idx() % len(self.reduce_warp_ids)`。 [flash_bwd_sm100.py 第 3474 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3474)

<a id="args-dec346f98478de"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`cute.arch.warp_idx()`。 [flash_bwd_sm100.py 第 3883 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3883)

<a id="args-e9664f0d4633f0"></a> `FlashAttentionBackwardSm100.kernel`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_sm100.py 第 1087 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1087)

<a id="args-6a8b20e41fbab2"></a> `FlashAttentionBackwardSm100.kernel`：`cute.arch.warp_idx()`。 [flash_bwd_sm100.py 第 1083 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1083)

<a id="args-76c0b9a6b97505"></a> `FlashAttentionBackwardSm100.load`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_sm100.py 第 1740 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1740)

<a id="args-6e5d3e120feefc"></a> `FlashAttentionBackwardSm100.mma`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_sm100.py 第 2351 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2351)

<a id="args-11090e04fd4974"></a> `FlashAttentionBackwardSm100.relay`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_sm100.py 第 1634 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1634)

<a id="args-413d791aa45993"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`cute.arch.warp_idx()`。 [flash_bwd_sm90.py 第 1646 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1646)

<a id="args-680cb582c6d616"></a> `FlashAttentionBackwardSm90.kernel`：`cute.arch.warp_idx()`。 [flash_bwd_sm90.py 第 671 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L671)

<a id="args-f91c124c26212c"></a> `FlashAttentionBackwardSm90.load`：`cute.arch.warp_idx()`。 [flash_bwd_sm90.py 第 874 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L874)

<a id="args-2f20914756de7e"></a> `FlashAttentionBackwardSm90.mma`：`cute.arch.warp_idx()`。 [flash_bwd_sm90.py 第 1441 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1441)

<a id="args-cfffc42e047d46"></a> `FlashAttentionBackwardSm90.mma`：`tidx // self.num_threads_per_warp_group`。 [flash_bwd_sm90.py 第 1141 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1141)

<a id="args-523d07678f5488"></a> `FlashAttentionForwardBase.epilogue`：`cute.arch.warp_idx()`。 [flash_fwd.py 第 409 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L409)

<a id="args-dd14cd1bbac6a8"></a> `FlashAttentionForwardSm100.correction_loop`：`cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 2504 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2504)

<a id="args-29f75637a095c2"></a> `FlashAttentionForwardSm100.kernel`：`cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 901 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L901)

<a id="args-362c2756182d6c"></a> `FlashAttentionForwardSm100.load`：`cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 1369 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1369)

<a id="args-6bc77baa88996f"></a> `FlashAttentionForwardSm100.softmax_loop`：`cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 1961 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1961)

<a id="args-632b9d98a59c92"></a> `FlashAttentionForwardSm100.softmax_step`：`cute.arch.warp_idx()`。 [flash_fwd_sm100.py 第 2369 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2369)

<a id="args-b3b693bc1d8d1a"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`cute.arch.warp_idx()`。 [flash_fwd_sm100_trace.py 第 1947 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1947)

<a id="args-e44f65570c73ce"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`cute.arch.warp_idx()`。 [flash_fwd_sm100_trace.py 第 2177 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2177)

<a id="args-191b091cb90972"></a> `FlashAttentionForwardSm100Simple.kernel`：`cute.arch.warp_idx()`。 [flash_fwd_sm100_trace.py 第 651 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L651)

<a id="args-640c6566455db9"></a> `FlashAttentionForwardSm100Simple.load`：`cute.arch.warp_idx()`。 [flash_fwd_sm100_trace.py 第 1058 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1058)

<a id="args-cfc5c546fb1d77"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`cute.arch.warp_idx()`。 [flash_fwd_sm100_trace.py 第 1588 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1588)

<a id="args-d74bb14d659f6b"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`cute.arch.warp_idx()`。 [flash_fwd_sm100_trace.py 第 1824 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1824)

<a id="args-def5cab20d9204"></a> `FlashAttentionForwardSm90.kernel`：`cute.arch.warp_idx()`。 [flash_fwd_sm90.py 第 441 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L441)

<a id="args-26bd95794793d5"></a> `FlashAttentionForwardSm90.load`：`cute.arch.warp_idx()`。 [flash_fwd_sm90.py 第 660 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L660)

<a id="args-c9f66711139b94"></a> `FlashAttentionForwardSm90.mma`：`tidx // self.num_threads_per_warp_group`。 [flash_fwd_sm90.py 第 966 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L966)

<a id="args-c1e16534390ca9"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`cute.arch.block_idx_in_cluster()`。 [flash_fwd_mla_sm100.py 第 2909 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2909)

<a id="args-f50ea03e8211e8"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`cute.arch.warp_idx()`。 [flash_fwd_mla_sm100.py 第 2906 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2906)

<a id="args-80ba7741750456"></a> `FlashAttentionMLAForwardSm100.kernel`：`cute.arch.block_idx_in_cluster()`。 [flash_fwd_mla_sm100.py 第 809 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L809)

<a id="args-3f8c6496f38ebc"></a> `FlashAttentionMLAForwardSm100.kernel`：`cute.arch.warp_idx()`。 [flash_fwd_mla_sm100.py 第 805 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L805)

<a id="args-b8fd9c0c1db0b9"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`cute.arch.block_idx_in_cluster()`。 [flash_fwd_mla_sm100.py 第 1392 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1392)

<a id="args-89f855eeecf1f6"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`cute.arch.warp_idx()`。 [flash_fwd_mla_sm100.py 第 1394 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1394)

<a id="args-4113df984fc3e5"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`cute.arch.block_idx_in_cluster()`。 [flash_fwd_mla_sm100.py 第 2516 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2516)

<a id="args-74f2357fc65197"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`cute.arch.warp_idx()`。 [flash_fwd_mla_sm100.py 第 2513 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2513)

<a id="args-e85d44f3a27132"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_sm100.py 第 1766 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1766)

<a id="args-5b2c4d523dc0bd"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`cute.arch.warp_idx()`。 [flash_bwd_mla_sm100.py 第 1763 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1763)

<a id="args-9793cae2cea3ac"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_sm100.py 第 1995 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1995)

<a id="args-82fff4b5d4c35c"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`cute.arch.warp_idx()`。 [flash_bwd_mla_sm100.py 第 1997 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1997)

<a id="args-400b7d2fd666d2"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_sm100.py 第 701 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L701)

<a id="args-2bff595dd2efd0"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`cute.arch.warp_idx()`。 [flash_bwd_mla_sm100.py 第 697 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L697)

<a id="args-4203ee456f73d4"></a> `FlashAttentionSparseMLABackwardSm100.load`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_sm100.py 第 1319 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1319)

<a id="args-aeb589461b6a5b"></a> `FlashAttentionSparseMLABackwardSm100.load_cpasync`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_sm100.py 第 1178 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1178)

<a id="args-25e2510c0de901"></a> `FlashAttentionSparseMLABackwardSm100.load_cpasync`：`cute.arch.warp_idx()`。 [flash_bwd_mla_sm100.py 第 1180 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1180)

<a id="args-576d9ae9afbaa6"></a> `GatedDeltaNetChunkedKernel.kernel`：`cute.arch.warp_idx()`。 [gated_delta_net_chunked.py 第 906 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L906)

<a id="args-a6e3c2791d5bb1"></a> `GemmSm100.kernel`：`cute.arch.block_idx_in_cluster()`。 [gemm_sm100.py 第 920 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L920)

<a id="args-8b6567925fda9c"></a> `GemmSm100.kernel`：`cute.arch.warp_idx()`。 [gemm_sm100.py 第 898 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L898)

<a id="args-33b01518e686ba"></a> `GemmSm100.load_AB_gather_A`：`cute.arch.warp_idx()`。 [gemm_sm100.py 第 1782 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1782)

<a id="args-d99cf77bd3ea61"></a> `GemmSm100.load_AB_tma_gather`：`cute.arch.warp_idx()`。 [gemm_sm100.py 第 1845 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1845)

<a id="args-8c7366d2894a69"></a> `GemmSm120.kernel`：`cute.arch.block_idx_in_cluster()`。 [gemm_sm120.py 第 261 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L261)

<a id="args-6865338de46e33"></a> `GemmSm120.kernel`：`cute.arch.warp_idx()`。 [gemm_sm120.py 第 189 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L189)

<a id="args-8b3b11f3f45653"></a> `GemmSm120.kernel`：`tidx // self.num_threads_per_warp_group`。 [gemm_sm120.py 第 367 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L367)

<a id="args-8c263763aee222"></a> `GemmSm90.kernel`：`cute.arch.block_idx_in_cluster()`。 [gemm_sm90.py 第 661 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L661)

<a id="args-73f3cd3aaa63e2"></a> `GemmSm90.kernel`：`cute.arch.warp_idx()`。 [gemm_sm90.py 第 586 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L586)

<a id="args-7f12cf423b3453"></a> `GemmSm90.kernel`：`tidx // self.num_threads_per_warp_group`。 [gemm_sm90.py 第 765 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L765)

<a id="args-ba6eb3d93ed6eb"></a> `GemmSm90.load_AB_gather_A`：`cute.arch.warp_idx()`。 [gemm_sm90.py 第 967 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L967)

<a id="args-75f418e8f9e6d7"></a> `GroupedQueryAttentionDecode.decode`：`tidx // warp_threads`。 [gqa_decode.py 第 609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L609)

<a id="args-902a255f89f439"></a> `GroupedQueryAttentionDecode.decode`：`tidx // warpgroup_threads`。 [gqa_decode.py 第 610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L610)

<a id="args-0168f8c5984b45"></a> `GroupedQueryAttentionDecodePaged.decode`：`tidx // warp_threads`。 [gqa_decode_paged.py 第 622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L622)

<a id="args-5ef1eb8f4653d3"></a> `GroupedQueryAttentionDecodePaged.decode`：`tidx // warpgroup_threads`。 [gqa_decode_paged.py 第 623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L623)

<a id="args-19cb20f9589396"></a> `KDAChunkwise.kernel`：`cute.arch.warp_idx()`。 [kda_fully_fused_sm100_wip.py 第 942 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L942)

<a id="args-c58a09cb007dc7"></a> `LinearAttentionChunkwise.kernel`：`cute.arch.warp_idx()`。 [linear_attn_sm100.py 第 721 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L721)

[返回cute.arch.make_warp_uniform 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
