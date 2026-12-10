# cpasync.prefetch_descriptor · 调用时的参数与作用域（3）

预取 TMA 描述符以减小使用时的等待。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c8514063d4658a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_b`。 [dense_blockscaled_gemm_sm103.py 第 619 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L619)

<a id="args-efbfc53d1d7ce8"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_c`。 [dense_blockscaled_gemm_sm103.py 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L621)

<a id="args-16ef97239bb642"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfa`。 [dense_blockscaled_gemm_sm103.py 第 623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L623)

<a id="args-22cc63e2d0804d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfb`。 [dense_blockscaled_gemm_sm103.py 第 624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L624)

<a id="args-37b862af60513a"></a> `_FullyFusedDeltaRuleSm120.kernel`：`tma_atom_k`。 [delta_rule_sm120.py 第 1693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1693)

<a id="args-f55e09009f868c"></a> `_FullyFusedDeltaRuleSm120.kernel`：`tma_atom_o`。 [delta_rule_sm120.py 第 1695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1695)

<a id="args-351860de8c1e1d"></a> `_FullyFusedDeltaRuleSm120.kernel`：`tma_atom_q`。 [delta_rule_sm120.py 第 1692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1692)

<a id="args-256d3685345e90"></a> `_FullyFusedDeltaRuleSm120.kernel`：`tma_atom_v`。 [delta_rule_sm120.py 第 1694 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1694)

<a id="args-ce967465fb71fe"></a> `_FullyFusedDeltaRuleSm90.kernel`：`tma_atom_k`。 [delta_rule_sm90.py 第 1981 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1981)

<a id="args-117367117d8b48"></a> `_FullyFusedDeltaRuleSm90.kernel`：`tma_atom_o`。 [delta_rule_sm90.py 第 1983 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1983)

<a id="args-1685017af34b46"></a> `_FullyFusedDeltaRuleSm90.kernel`：`tma_atom_q`。 [delta_rule_sm90.py 第 1980 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1980)

<a id="args-5775185561a2dd"></a> `_FullyFusedDeltaRuleSm90.kernel`：`tma_atom_v`。 [delta_rule_sm90.py 第 1982 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1982)

<a id="args-40a8d8be898258"></a> `dKGemmKernel.kernel`：`tma_atom_Q`。 [flash_bwd_mla_dk_sm100.py 第 442 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L442)

<a id="args-dad83bc8cebb16"></a> `dKGemmKernel.kernel`：`tma_atom_dS`。 [flash_bwd_mla_dk_sm100.py 第 441 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L441)

<a id="args-d0471636da84dc"></a> `dQdQvGemmKernel.kernel`：`tma_atom_dQ`。 [flash_bwd_mla_dq_dqv_sm100.py 第 477 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L477)

<a id="args-dc201f1f0fd2b0"></a> `dQdQvGemmKernel.kernel`：`tma_atom_dQv`。 [flash_bwd_mla_dq_dqv_sm100.py 第 475 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L475)

<a id="args-3948bfae302c64"></a> `dQdQvGemmKernel.kernel`：`tma_atom_dS`。 [flash_bwd_mla_dq_dqv_sm100.py 第 474 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L474)

<a id="args-e2f33ac4ff0bc2"></a> `kernel`：`tma_atom`。 [racecheck_repro_1d_tensor.py 第 46 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L46)

<a id="args-7698ee8944cc79"></a> `kernel`：`tma_atom_a`。 [dense_gemm_2.py 第 145 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L145)

<a id="args-eb177cd98aeae1"></a> `kernel`：`tma_atom_b`。 [dense_gemm_2.py 第 146 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L146)

<a id="args-c8f1409b984e62"></a> `kernel`：`tma_atom_c`。 [dense_gemm_5.py 第 200 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L200)

[返回cpasync.prefetch_descriptor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
