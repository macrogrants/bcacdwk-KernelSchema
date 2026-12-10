# cute.size_in_bytes · 调用时的参数与作用域（4）

按元素类型和布局计算该缓冲需要的字节。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-880c980f6256f5"></a> `build_mla_fp8_launch_params`：`q_dtype`，`q_smem_layout`。 [collective_builder.py 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L809)

<a id="args-801170da68eb84"></a> `build_mla_fp8_launch_params`：`v_dtype`，`cute.select(vc_smem_layout_staged, mode=[0, 1, 2])`。 [collective_builder.py 第 839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L839)

<a id="args-175ad63661fcc5"></a> `build_mla_launch_params`：`k_dtype`，`cute.select(kc_smem_layout_staged, mode=[0, 1, 2])`。 [collective_builder.py 第 495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L495)

<a id="args-1474853379088a"></a> `build_mla_launch_params`：`q_dtype`，`q_latent_smem_layout`。 [collective_builder.py 第 485 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L485)

<a id="args-2d344ba6566aaa"></a> `build_mla_launch_params`：`q_dtype`，`q_rope_smem_layout`。 [collective_builder.py 第 490 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L490)

<a id="args-a2d090b43aaea2"></a> `dKGemmKernel.__call__`：`self.ab_dtype`，`Q_smem_layout_stage_one`。 [flash_bwd_mla_dk_sm100.py 第 231 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L231)

<a id="args-410d63f4685b56"></a> `dKGemmKernel.__call__`：`self.ab_dtype`，`dS_smem_layout_stage_one`。 [flash_bwd_mla_dk_sm100.py 第 249 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L249)

<a id="args-37de4da8eccf20"></a> `dKGemmKernel.__call__`：`self.ab_dtype`，`self.Q_smem_layout`。 [flash_bwd_mla_dk_sm100.py 第 306 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L306)

<a id="args-00f28ac0743d2f"></a> `dKGemmKernel.__call__`：`self.ab_dtype`，`self.dS_smem_layout`。 [flash_bwd_mla_dk_sm100.py 第 310 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L310)

<a id="args-dc2fa72266f380"></a> `dKGemmKernel.__call__`：`self.c_dtype`，`self.dK_smem_layout`。 [flash_bwd_mla_dk_sm100.py 第 235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L235)

<a id="args-81b288453a3ff4"></a> `dKGemmKernel.__call__`：`self.idx_dtype`，`self.I_smem_layout_staged`。 [flash_bwd_mla_dk_sm100.py 第 243 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L243)

<a id="args-8f887f18712a6c"></a> `dQdQvGemmKernel.__call__`：`self.ds_dtype`，`dS_smem_layout`。 [flash_bwd_mla_dq_dqv_sm100.py 第 315 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L315)

<a id="args-9cc36fdf40c31b"></a> `kernel`：`io_dtype`，`cute.select(a_smem_layout, mode=[0, 1, 2])`。 [dense_gemm_2.py 第 149 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L149)

<a id="args-224e47ef173687"></a> `kernel`：`io_dtype`，`cute.select(b_smem_layout, mode=[0, 1, 2])`。 [dense_gemm_2.py 第 151 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L151)

<a id="args-afce91b6dd4d9f"></a> `sgemm_host`：`cutlass.Float32`，`lo`。 [mma_atom.py 第 132 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L132)

[返回cute.size_in_bytes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
