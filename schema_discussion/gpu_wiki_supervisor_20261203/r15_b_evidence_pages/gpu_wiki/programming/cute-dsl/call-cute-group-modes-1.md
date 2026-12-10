# cute.group_modes · 调用时的参数与作用域（1）

合并指定半开区间内的 mode 并保留嵌套逻辑。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-67c82ab4ec98a4"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`gA_mkl`，`0`，`2`。 [dense_gemm_bf16_fp4_blackwell.py 第 596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L596)

<a id="args-80306956257c41"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`gB_packed_kn`，`0`，`2`。 [dense_gemm_bf16_fp4_blackwell.py 第 607 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L607)

<a id="args-e07e105f2c9fc4"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`gB_sf_kn`，`0`，`2`。 [dense_gemm_bf16_fp4_blackwell.py 第 617 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L617)

<a id="args-9506c1805ca952"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`sA`，`0`，`2`。 [dense_gemm_bf16_fp4_blackwell.py 第 595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L595)

<a id="args-6981b33c1f6607"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`sB_packed`，`0`，`2`。 [dense_gemm_bf16_fp4_blackwell.py 第 606 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L606)

<a id="args-a65efd684df02a"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`sB_sf`，`0`，`2`。 [dense_gemm_bf16_fp4_blackwell.py 第 616 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L616)

<a id="args-12e546a6411848"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`sC`，`0`，`2`。 [dense_gemm_bf16_fp4_blackwell.py 第 932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L932)

<a id="args-90ce0dd354f243"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`gdK_stage`，`0`，`2`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3097 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3097)

<a id="args-ea957e0f9855f8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`gdV_stage`，`0`，`2`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3054 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3054)

<a id="args-eb8e1f3deee81c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`sdK_stage`，`0`，`2`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3096 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3096)

<a id="args-2f7469cb8f8d1b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`sdV_stage`，`0`，`2`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3053 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3053)

<a id="args-eaf70c9e705f96"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sK`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1866 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1866)

<a id="args-c4c6c6c115b1f8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sQ`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1873 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1873)

<a id="args-9312ea52cc4d97"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sQT`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1880 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1880)

<a id="args-d1fa2061e38bef"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sV`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1887 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1887)

<a id="args-f2305f0baa7fc8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sdO`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1894 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1894)

<a id="args-3a9c9fd61d2788"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sdOT`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1901 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1901)

<a id="args-9bdb04fce247bf"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tSTgK`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1867 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1867)

<a id="args-a1d7c16ef4c64b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tSTgQ`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1874 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1874)

<a id="args-fef7ec3ffdcb61"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tdKgQT`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1881 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1881)

<a id="args-2361bd749b2cd1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tdPTgV`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1888 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1888)

<a id="args-8a527594744ec0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tdPTgdO`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1895 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1895)

<a id="args-56e4ce1afedfda"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tdVgdOT`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1902 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1902)

<a id="args-91df53b696ec08"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`gdQ_stage`，`0`，`2`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2268)

<a id="args-2f08f34291b8e8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`sdQ_stage`，`0`，`2`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2267 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2267)

<a id="args-2a98057827407d"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sK`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1016 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1016)

<a id="args-52242a0d856292"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sKT`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1056 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1056)

<a id="args-f8e613329b9217"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sQ`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1004 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1004)

<a id="args-8996bfc784d0e3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sV`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1043 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1043)

<a id="args-66ff01b3a4c3e3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sdO`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1031 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1031)

<a id="args-a194cced9c91eb"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tSgK_kdl`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1017 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1017)

<a id="args-1f457fa766313b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tSgQ_qdl`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1005 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1005)

<a id="args-1e58d20eec76e6"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tSgV_dkl`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1044 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1044)

<a id="args-abb5d35d71a13d"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdPgdO_qdl`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1032 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1032)

<a id="args-90c2c2c789d417"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdQgK_dkl`，`0`，`3`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1057 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1057)

<a id="args-214dfe10be705b"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`sK`，`0`，`3`。 [sm100_hd256_2cta_fmha_forward.py 第 883 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L883)

<a id="args-5062621381d948"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`sQ`，`0`，`3`。 [sm100_hd256_2cta_fmha_forward.py 第 861 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L861)

<a id="args-6c34bca7f2f4de"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`sV`，`0`，`3`。 [sm100_hd256_2cta_fmha_forward.py 第 894 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L894)

<a id="args-f23cf052644119"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tSgK_kdl`，`0`，`3`。 [sm100_hd256_2cta_fmha_forward.py 第 884 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L884)

<a id="args-8d0d4bdea3b55a"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tSgQ_qdl`，`0`，`3`。 [sm100_hd256_2cta_fmha_forward.py 第 862 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L862)

<a id="args-470d01e9badc12"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tSgV_dkl`，`0`，`3`。 [sm100_hd256_2cta_fmha_forward.py 第 895 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L895)

<a id="args-0684556febc7d2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`qk_params.sQ`，`0`，`3`。 [mla_decode_fp16.py 第 1717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1717)

<a id="args-5af3c2a751c6e2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`qk_params.sQ_rope`，`0`，`3`。 [mla_decode_fp16.py 第 1725 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1725)

<a id="args-25ae5e33a8d90e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`tSgQL`，`0`，`3`。 [mla_decode_fp16.py 第 1718 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1718)

<a id="args-8ca28706cb1874"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`tSgQR`，`0`，`3`。 [mla_decode_fp16.py 第 1726 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1726)

<a id="args-ff63d51461ca03"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`qk_params.sQ`，`0`，`3`。 [mla_decode_fp8.py 第 1874 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1874)

<a id="args-4549333a6a1dd3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`qk_params.sQ_rope`，`0`，`3`。 [mla_decode_fp8.py 第 1882 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1882)

<a id="args-67bd8db08e92dd"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`tSgQL`，`0`，`3`。 [mla_decode_fp8.py 第 1875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1875)

<a id="args-d6830966e3ac5d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`tSgQR`，`0`，`3`。 [mla_decode_fp8.py 第 1883 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1883)

<a id="args-14e1d11c78a6e6"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_gmem_copy_and_partition`：`gC_epi`，`0`，`2`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3058 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3058)

<a id="args-9dbf3944079fd0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_gmem_copy_and_partition`：`sC`，`0`，`2`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3057 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3057)

<a id="args-016cbdc9e43bff"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`bSG_gC`，`1`，`cute.rank(bSG_gC)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2572)

<a id="args-d82537f49b7ee7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`sB`，`0`，`3`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1412)

<a id="args-434f4afa145b71"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`sSFB`，`0`，`3`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1426)

<a id="args-15e2acbd9766be"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCgB`，`0`，`3`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1413)

<a id="args-846a78b3711fa2"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCgSFB`，`0`，`3`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1427)

<a id="args-def269c07be704"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2571)

<a id="args-691a9f7d84b04d"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：`gTensor`，`0`，`2`。 [delta_rule_cp_sm90.py 第 1844 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1844)

<a id="args-d2ee8926c0f181"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：`sTensor_stage`，`0`，`2`。 [delta_rule_cp_sm90.py 第 1843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1843)

<a id="args-e5f1fb47007628"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：`gTensor`，`0`，`2`。 [delta_rule_cp_sm90.py 第 711 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L711)

<a id="args-b315c1aa6b17f7"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：`sTensor_stage`，`0`，`2`。 [delta_rule_cp_sm90.py 第 710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L710)

<a id="args-04fd9c4bdcb5f2"></a> `CPDeltaRulePrefillSm90.load_t_tma`：`gT`，`0`，`2`。 [delta_rule_cp_sm90.py 第 2443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2443)

<a id="args-e131f7520b671d"></a> `CPDeltaRulePrefillSm90.load_t_tma`：`sT_stage`，`0`，`2`。 [delta_rule_cp_sm90.py 第 2442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2442)

<a id="args-11fbfd84c89038"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：`gK`，`0`，`2`。 [delta_rule_cp_sm90.py 第 82 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L82)

<a id="args-6ac065240c9687"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：`sK_DS`，`0`，`2`。 [delta_rule_cp_sm90.py 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L81)

[返回cute.group_modes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
