# pipeline.CooperativeGroup · 调用时的参数与作用域（1）

指定 pipeline 的线程或线程块参与组，成员数要和 arrival 口径配对。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6b581444b26d33"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`pipeline.Agent.Thread`。 [dense_gemm_bf16_fp4_blackwell.py 第 525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L525)

<a id="args-6954f89cf34f54"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`pipeline.Agent.Thread`，`consumer_arrive_cnt`。 [dense_gemm_bf16_fp4_blackwell.py 第 530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L530)

<a id="args-75263908d090f5"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`pipeline.Agent.Thread`，`self.num_mma_warps * self.num_threads_per_warp`。 [dense_gemm_bf16_fp4_blackwell.py 第 959 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L959)

<a id="args-11dd48152d2c35"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`pipeline.Agent.Thread`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1050 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1050)

<a id="args-48b17a322f0072"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`pipeline.Agent.Thread`，`num_clc_consumer_threads`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1061 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1061)

<a id="args-f2496f8a71c1c0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_compute_mma_P_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3359 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3359)

<a id="args-08855e7f9a74f9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_compute_mma_P_pipeline`：`pipeline.Agent.Thread`，`self.num_compute_warps * self.threads_per_warp * cluster_layout_vmnk.shape[0][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3354 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3354)

<a id="args-b47a1e8c21d3a9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_compute_mma_dS_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3379 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3379)

<a id="args-a9528023a18a7a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_compute_mma_dS_pipeline`：`pipeline.Agent.Thread`，`self.num_compute_warps * self.threads_per_warp * cluster_layout_vmnk.shape[0][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3374)

<a id="args-7629fc354ba793"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_compute_LSE_pipeline`：`pipeline.Agent.Thread`，`self.threads_per_warp`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3279)

<a id="args-3a06cd75e0a4d4"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_compute_LSE_pipeline`：`pipeline.Agent.Thread`，`self.threads_per_warp * self.num_compute_warps`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3284 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3284)

<a id="args-2c7b9b97c7d5ea"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_compute_sum_OdO_pipeline`：`pipeline.Agent.Thread`，`self.threads_per_warp`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3298 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3298)

<a id="args-a9451e9415772e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_compute_sum_OdO_pipeline`：`pipeline.Agent.Thread`，`self.threads_per_warp * self.num_compute_warps`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3303 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3303)

<a id="args-bd5acc547579fb"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_K_pipeline`：`pipeline.Agent.Thread`，`len([self.load_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3194 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3194)

<a id="args-e0abfd39cbc8bf"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_K_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3197 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3197)

<a id="args-23aa0b9fe42668"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_QT_pipeline`：`pipeline.Agent.Thread`，`len([self.load_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3245 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3245)

<a id="args-cacaa8e4f46535"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_QT_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3248 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3248)

<a id="args-1408d92b455e27"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_Q_pipeline`：`pipeline.Agent.Thread`，`len([self.load_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3228 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3228)

<a id="args-182e17fcbb61f1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_Q_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3231 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3231)

<a id="args-c0bcce31f6a31c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_V_pipeline`：`pipeline.Agent.Thread`，`len([self.load_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3211 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3211)

<a id="args-c6adf18c167994"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_V_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3214 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3214)

<a id="args-73f10346e161eb"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_dO_pipeline`：`pipeline.Agent.Thread`，`len([self.load_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3262)

<a id="args-adb5e2c8fe4f0a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_load_mma_dO_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3265 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3265)

<a id="args-13f7137ded8b7d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_mma_compute_S_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3317 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3317)

<a id="args-48368fd4ca5bad"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_mma_compute_S_pipeline`：`pipeline.Agent.Thread`，`self.num_compute_warps * self.threads_per_warp * cluster_layout_vmnk.shape[0][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3321 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3321)

<a id="args-41e009528f271a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_mma_compute_dKdV_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3396 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3396)

<a id="args-2bb70c06f25d8a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_mma_compute_dKdV_pipeline`：`pipeline.Agent.Thread`，`self.num_compute_warps * self.threads_per_warp * cluster_layout_vmnk.shape[0][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3400 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3400)

<a id="args-4c1287b209b1fd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_mma_compute_dP_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3336 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3336)

<a id="args-18a1baf3c087dd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.make_and_init_mma_compute_dP_pipeline`：`pipeline.Agent.Thread`，`self.num_compute_warps * self.threads_per_warp * cluster_layout_vmnk.shape[0][0]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3340 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3340)

<a id="args-751e8a45e35d0b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`pipeline.Agent.Thread`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 766 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L766)

<a id="args-572f068589c405"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`pipeline.Agent.Thread`，`num_clc_consumer_threads`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 778 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L778)

<a id="args-0902b91ba74780"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`pipeline.Agent.Thread`。 [sm100_hd256_2cta_fmha_forward.py 第 690 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L690)

<a id="args-8d70b4e1333d3b"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`pipeline.Agent.Thread`，`num_clc_consumer_threads`。 [sm100_hd256_2cta_fmha_forward.py 第 702 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L702)

<a id="args-56b04c68076c1c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_load_pt_pipeline`：`pipeline.Agent.Thread`，`self.threads_per_warp * len([self.load_pt_warp_id])`。 [mla_decode_fp16.py 第 3290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3290)

<a id="args-2b48f524780ab4"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_load_pt_pipeline`：`pipeline.Agent.Thread`，`self.threads_per_warp * len([self.load_tma_warp_id])`。 [mla_decode_fp16.py 第 3294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3294)

<a id="args-8660ae81a949be"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_load_qkv_pipeline`：`pipeline.Agent.Thread`，`len([self.load_tma_warp_id])`。 [mla_decode_fp16.py 第 3323 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3323)

<a id="args-f7fba052670a8c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_load_qkv_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [mla_decode_fp16.py 第 3326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3326)

<a id="args-bd17d55c2f1aab"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_o_pipeline`：`pipeline.Agent.Thread`，`consumer_thread_size`。 [mla_decode_fp16.py 第 3460 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3460)

<a id="args-5a09b65ca701bd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_o_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [mla_decode_fp16.py 第 3452 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3452)

<a id="args-424be7bfc679c8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_s_pipeline`：`pipeline.Agent.Thread`，`consumer_thread_size`。 [mla_decode_fp16.py 第 3361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3361)

<a id="args-ac2d01dbccce4d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_mma_s_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [mla_decode_fp16.py 第 3353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3353)

<a id="args-60c2e3bedf5ddf"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_p_cor_pipeline`：`pipeline.Agent.Thread`，`producer_thread_size`。 [mla_decode_fp16.py 第 3422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3422)

<a id="args-47e13dbd4796d8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_p_mma_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_warp_id])`。 [mla_decode_fp16.py 第 3397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3397)

<a id="args-7f1a1d1efb32bc"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_and_init_p_mma_pipeline`：`pipeline.Agent.Thread`，`producer_thread_size`。 [mla_decode_fp16.py 第 3393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3393)

<a id="args-d49af3f576d0ea"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_load_qkv_pipeline`：`pipeline.Agent.Thread`，`len([self.load_tma_k_warp_id])`。 [mla_decode_fp8.py 第 3724 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3724)

<a id="args-4bf7c7234ee74e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_load_qkv_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_qk_warp_id])`。 [mla_decode_fp8.py 第 3727 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3727)

<a id="args-177547343b48b8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_o_pipeline`：`pipeline.Agent.Thread`，`consumer_thread_size`。 [mla_decode_fp8.py 第 3861 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3861)

<a id="args-b547824bd193e0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_o_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_pv_warp_id])`。 [mla_decode_fp8.py 第 3853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3853)

<a id="args-688dddaf56a177"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_s_pipeline`：`pipeline.Agent.Thread`，`consumer_thread_size`。 [mla_decode_fp8.py 第 3762 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3762)

<a id="args-22e99cd56e5946"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_mma_s_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_qk_warp_id])`。 [mla_decode_fp8.py 第 3754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3754)

<a id="args-07261a0281a3e1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_p_cor_pipeline`：`pipeline.Agent.Thread`，`producer_thread_size`。 [mla_decode_fp8.py 第 3823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3823)

<a id="args-19080596ccf9b6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_p_mma_pipeline`：`pipeline.Agent.Thread`，`len([self.mma_pv_warp_id])`。 [mla_decode_fp8.py 第 3798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3798)

<a id="args-f489b911b0c11b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_and_init_p_mma_pipeline`：`pipeline.Agent.Thread`，`producer_thread_size`。 [mla_decode_fp8.py 第 3794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3794)

<a id="args-e49cb47e63dbb3"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1224)

<a id="args-fb34b7153dc3ec"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`，`32 * cute.size(cluster_layout_vmnk, mode=[0])`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1233)

<a id="args-6e978c692bea52"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`，`32 * len(self.epilog_warp_id)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2477)

<a id="args-728edc2be1b67f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_acc_consumer_threads`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1271 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1271)

<a id="args-46dedd90cf09c9"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1252)

<a id="args-399087bf789e09"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_per_warp * 1`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1283 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1283)

<a id="args-ed00229695358e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_per_warp * 4`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1215)

<a id="args-2ddfc42329863c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_wo_sched`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1287 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1287)

<a id="args-fd971e8c8d2f50"></a> `CPDeltaRuleFixupSm90.kernel`：`pipeline.Agent.Thread`，`1`。 [delta_rule_cp_sm90.py 第 2149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2149)

<a id="args-6f799f6e7c901b"></a> `CPDeltaRuleFixupSm90.kernel`：`pipeline.Agent.Thread`，`4`。 [delta_rule_cp_sm90.py 第 2150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2150)

<a id="args-29e60488d3eb47"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`1`。 [delta_rule_cp_sm90.py 第 1400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1400)

<a id="args-6cad6f9b034831"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`256`。 [delta_rule_cp_sm90.py 第 1403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1403)

[返回pipeline.CooperativeGroup 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
