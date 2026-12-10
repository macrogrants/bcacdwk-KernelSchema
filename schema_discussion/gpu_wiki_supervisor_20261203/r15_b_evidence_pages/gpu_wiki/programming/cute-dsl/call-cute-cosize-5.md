# cute.cosize · 调用时的参数与作用域（5）

按布局映射求所需存储跨度，分配时要计入 stride 的空位。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-26fe0b8bbdf119"></a> `TileStore.smem_struct_field`：`smem_layout`。 [epi_ops.py 第 519 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L519)

<a id="args-97c4f500f4d5a2"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`alpha_storage_layout`。 [delta_rule_sm120.py 第 1595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1595)

<a id="args-73801e93b50c76"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`beta_storage_layout`。 [delta_rule_sm120.py 第 1600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1600)

<a id="args-028ad2056e2d3d"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`k_storage_layout_sd`。 [delta_rule_sm120.py 第 1572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1572)

<a id="args-1542aca4dbbf89"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`kk_storage_layout`。 [delta_rule_sm120.py 第 1585 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1585)

<a id="args-b544db1d1c5bbe"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`o_storage_layout`。 [delta_rule_sm120.py 第 1590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1590)

<a id="args-7ff8e84faec1d8"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`q_storage_layout`。 [delta_rule_sm120.py 第 1568 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1568)

<a id="args-8170a963383416"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`qk_storage_layout`。 [delta_rule_sm120.py 第 1580 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1580)

<a id="args-2423b6b748e5f3"></a> `_FullyFusedDeltaRuleSm120.__call__.SharedStorage`：`v_storage_layout_sd`。 [delta_rule_sm120.py 第 1576 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1576)

<a id="args-f79bdf290d6e0a"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`alpha_storage_layout`。 [delta_rule_sm90.py 第 1878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1878)

<a id="args-d2a2f6b28b896f"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`beta_storage_layout`。 [delta_rule_sm90.py 第 1883 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1883)

<a id="args-a1a261b4437b46"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`k_storage_layout_sd`。 [delta_rule_sm90.py 第 1855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1855)

<a id="args-6a38c654a6a912"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`kk_storage_layout`。 [delta_rule_sm90.py 第 1868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1868)

<a id="args-19340e3c9022e3"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`o_storage_layout`。 [delta_rule_sm90.py 第 1873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1873)

<a id="args-55dd0145dc1f2e"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`q_storage_layout`。 [delta_rule_sm90.py 第 1851 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1851)

<a id="args-0f9ebeaf324b81"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`qk_storage_layout`。 [delta_rule_sm90.py 第 1863 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1863)

<a id="args-6eba813092f72d"></a> `_FullyFusedDeltaRuleSm90.__call__.SharedStorage`：`v_storage_layout_sd`。 [delta_rule_sm90.py 第 1859 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1859)

<a id="args-6643ee8d3e479a"></a> `build_fmha_launch_params.SharedStorage`：`k_smem_layout_staged`。 [collective_builder.py 第 206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L206)

<a id="args-adc5d484f53496"></a> `build_fmha_launch_params.SharedStorage`：`o_smem_layout_staged`。 [collective_builder.py 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L198)

<a id="args-3156fcaa69472d"></a> `build_fmha_launch_params.SharedStorage`：`q_smem_layout_staged`。 [collective_builder.py 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L202)

<a id="args-2a80a35cb9687d"></a> `build_mla_fp8_launch_params.FP8SplitKVKernelSharedStorage`：`kc_latent_smem_layout_staged`。 [collective_builder.py 第 868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L868)

<a id="args-ca70a75e5c8d81"></a> `build_mla_fp8_launch_params.FP8SplitKVKernelSharedStorage`：`kc_rope_smem_layout_staged`。 [collective_builder.py 第 872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L872)

<a id="args-870f7435b35f23"></a> `build_mla_fp8_launch_params.FP8SplitKVKernelSharedStorage`：`p_smem_layout_staged`。 [collective_builder.py 第 864 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L864)

<a id="args-76953b8a4213b3"></a> `build_mla_fp8_launch_params.FP8SplitKVKernelSharedStorage`：`q_latent_smem_layout_staged`。 [collective_builder.py 第 876 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L876)

<a id="args-65a2e51609f84f"></a> `build_mla_fp8_launch_params.FP8SplitKVKernelSharedStorage`：`q_rope_smem_layout_staged`。 [collective_builder.py 第 880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L880)

<a id="args-52c9c583f822fc"></a> `build_mla_fp8_launch_params.FP8SplitKVKernelSharedStorage`：`vc_smem_layout_staged`。 [collective_builder.py 第 884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L884)

<a id="args-c091ee12a11887"></a> `build_mla_launch_params.SplitKVKernelSharedStorage`：`kc_smem_layout_staged`。 [collective_builder.py 第 530 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L530)

<a id="args-542ab968abffff"></a> `build_mla_launch_params.SplitKVKernelSharedStorage`：`p_smem_layout_staged`。 [collective_builder.py 第 534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L534)

<a id="args-c2867940873c97"></a> `build_mla_launch_params.SplitKVKernelSharedStorage`：`q_latent_smem_layout_staged`。 [collective_builder.py 第 522 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L522)

<a id="args-990ca7f600b1ea"></a> `build_mla_launch_params.SplitKVKernelSharedStorage`：`q_rope_smem_layout_staged`。 [collective_builder.py 第 526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L526)

<a id="args-54a72d8d2516d7"></a> `dKGemmKernel.__call__.SharedStorage`：`self.I_smem_layout_staged`。 [flash_bwd_mla_dk_sm100.py 第 364 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L364)

<a id="args-21cc58fe149652"></a> `dKGemmKernel.__call__.SharedStorage`：`self.Q_smem_layout_staged`。 [flash_bwd_mla_dk_sm100.py 第 372 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L372)

<a id="args-f2cec1716b2f64"></a> `dKGemmKernel.__call__.SharedStorage`：`self.dK_smem_layout_staged`。 [flash_bwd_mla_dk_sm100.py 第 376 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L376)

<a id="args-7b2767130c2d90"></a> `dKGemmKernel.__call__.SharedStorage`：`self.dS_smem_layout_staged`。 [flash_bwd_mla_dk_sm100.py 第 368 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L368)

<a id="args-42467eb8047d58"></a> `dQdQvGemmKernel.__call__`：`sK_layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 337 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L337)

<a id="args-970dd01e240514"></a> `dQdQvGemmKernel.__call__`：`sV_layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 338 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L338)

<a id="args-4f081449d2abd4"></a> `dQdQvGemmKernel.__call__`：`sdQ_layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 339 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L339)

<a id="args-2142c503b37b96"></a> `dQdQvGemmKernel.__call__`：`sdQv_layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 340 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L340)

<a id="args-7c868c6da0d966"></a> `dQdQvGemmKernel.__call__`：`sdS_layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 336 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L336)

<a id="args-d991324a3f5d9d"></a> `sm120_make_smem_layout_sfa`：`cute.filter_zeros(smem_layout)`。 [utils.py 第 566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L566)

<a id="args-05b285d42def47"></a> `sm120_make_smem_layout_sfb`：`cute.filter_zeros(smem_layout)`。 [utils.py 第 652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L652)

[返回cute.cosize 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
