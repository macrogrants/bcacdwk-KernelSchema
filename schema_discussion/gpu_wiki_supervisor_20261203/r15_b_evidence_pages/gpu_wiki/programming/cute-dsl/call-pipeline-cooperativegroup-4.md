# pipeline.CooperativeGroup · 调用时的参数与作用域（4）

指定 pipeline 的线程或线程块参与组，成员数要和 arrival 口径配对。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f35d63b7d4e3db"></a> `_FullyFusedDeltaRuleSm90.kernel`：`pipeline.Agent.Thread`，`NUM_STATE_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP`。 [delta_rule_sm90.py 第 2092 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2092)

<a id="args-5a67f5590d40a0"></a> `_FullyFusedDeltaRuleSm90.kernel`：`pipeline.Agent.Thread`，`NUM_STATE_MMA_WARP_GROUPS * WARPS_PER_WARP_GROUP`。 [delta_rule_sm90.py 第 2079 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2079)

<a id="args-c6e31bf699c6a5"></a> `dKGemmKernel.kernel`：`pipeline.Agent.Thread`。 [flash_bwd_mla_dk_sm100.py 第 465 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L465)

<a id="args-8791cc8e171731"></a> `dKGemmKernel.kernel`：`pipeline.Agent.Thread`，`32 * len(self.epilogue_warp_id)`。 [flash_bwd_mla_dk_sm100.py 第 888 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L888)

<a id="args-340cec77210e2d"></a> `dKGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_acc_consumer_threads`。 [flash_bwd_mla_dk_sm100.py 第 497 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L497)

<a id="args-5e32ca14272a1b"></a> `dKGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_clc_consumer_threads`。 [flash_bwd_mla_dk_sm100.py 第 513 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L513)

<a id="args-a32a94f80a721f"></a> `dKGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [flash_bwd_mla_dk_sm100.py 第 467 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L467)

<a id="args-5e6b3ac8c53338"></a> `dQdQvGemmKernel.kernel`：`pipeline.Agent.Thread`，`cute.arch.WARP_SIZE`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1047 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1047)

<a id="args-ff306dcf0d0a82"></a> `kernel`：`pipeline.Agent.Thread`。 [dense_gemm_2.py 第 154 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L154)

<a id="args-d35aeab7e836ce"></a> `kernel`：`pipeline.Agent.Thread`，`(2 if use_2cta_instrs else 1) * (threads_per_cta // 32)`。 [dense_gemm_6.py 第 248 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L248)

<a id="args-eec2239c2fcd32"></a> `kernel`：`pipeline.Agent.Thread`，`(2 if use_2cta_instrs else 1) * len(epilogue_warp_id)`。 [dense_gemm_7.py 第 260 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L260)

<a id="args-c3969775fbb538"></a> `kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [dense_gemm_3.py 第 173 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L173)

<a id="args-4c66549502b7f0"></a> `kernel`：`pipeline.Agent.Thread`，`threads_per_cta`。 [dense_gemm_2.py 第 162 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L162)

<a id="args-c0053bc8e3e218"></a> `make_thread_cooperative_group`：`pipeline.Agent.Thread`，`size`。 [pre_scan.py 第 36 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L36)

[返回pipeline.CooperativeGroup 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
