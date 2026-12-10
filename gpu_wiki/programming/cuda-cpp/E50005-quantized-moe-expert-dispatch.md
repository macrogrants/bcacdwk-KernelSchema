# E50005　低精度 MoE 的 expert 寻址和量化写回

把 (token,top-k 路,expert,score) 作完整路由键。令一个 token 的两个 id 落在不同 expert，另留一个空 expert，给两组权重/scale 不同数；记录每次 gather 到的原行和 scatter 回的 token。每个有效分支各贡献一次，未分配部分的初始状态与输出 ABI 也须验证。

适用条件为 CUDA C++，具体 MoE ABI、路由表、权重和 activation 的各自尺度。

<a id="contract"></a>

## 输入和验证

FP8 scaled 的激活 scale 经转置沿 128 展开，两个 expert 权重的尺度各沿两维按 128 展开；MXFP8 的 E8M0 scale 字节必须小于 255。NVFP4 的权重、可选 token scale、输出 scale 分属不同阶段，历史接口返回含输出的单元素列表。各函数舍入顺序独立，BF16 路径的第三次舍入不能代替这些量化步骤。

<a id="fp8-mxfp4-fused-moe"></a>

## fp8_mxfp4_fused_moe

FP8 激活与 packed MXFP4 expert 权重分别解码，送入两次不同方向的投影；核每个 expert 的 scale 与路由分配相符。原位写指定输出，返回 None。

<a id="fp8-scaled-fused-moe"></a>

## fp8_scaled_fused_moe

hidden-state scale 经转置后按 128 展开，两个 expert 权重的 scale 各沿两维按 128 展开。第二次投影按 score 累积，最后写回 output。返回输出 tensor。

<a id="mxfp8-fused-moe"></a>

## mxfp8_fused_moe

MXFP8 的 scale 由编码恢复。参考要求 E8M0 字节小于 255；NaN scale 在本输入域之外。逐 expert 检查 scale 在行/K 两轴的扩展。原位写指定输出，返回 None。

<a id="nvfp4-fused-moe"></a>

## nvfp4_fused_moe

NVFP4 权重的 scale、可选每 token scale 和输出 scale 分属不同步骤；输出缓冲按入口交还为单元素列表。将它当成普通裸 tensor 会使调用者的返回 ABI 变化。返回单元素列表。

<a id="fi-trace-moe-fp4-block-scale-default-routing-topk8-e32-h7168-i2048"></a>

## moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp4_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=0。全体 logits 做 softmax，再取 TopK，保留全体归一化后的选中权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP4 入口返回张量列表，快照的 output 是结果字段。

```python
def trtllm_fp4_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm1_bias, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, gemm2_weights,
    gemm2_weights_scale, gemm2_bias, output1_scale_scalar, output1_scale_gate_scalar,
    output2_scale_scalar, num_experts, top_k, n_group, topk_group, intermediate_size,
    local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type=0,
    do_finalize=True, enable_pdl=None, activation_type=ActivationType.Swiglu.value,
    per_token_scale=None, output=None, tune_max_num_tokens=8192, norm_topk_prob=True,
    routing_replay_out=None,
):
    ...
```

声明返回 `List[Tensor]`。

快照轴为 seq_len 可变（Number of tokens），num_experts=256（Total number of experts），top_k=8（Number of experts selected per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of FC1 (2 × intermediate_size for SwiGLU)），num_packed_hidden=3584（Packed hidden dimension (hidden_size // 2 for NvFP4)），num_fp4_hidden_blocks=448（Number of FP4 scale blocks along hidden_size (hidden_size // 16 for NvFP4)），num_packed_intermediate=1024（Packed intermediate dimension (intermediate_size // 2 for NvFP4)），num_fp4_intermediate_blocks=128（Number of FP4 scale blocks along intermediate_size (intermediate_size // 16 for NvFP4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · bfloat16 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · unknown · 快照可省 · Bias added to routing logits. Pass None when not used. |
| 输入 | hidden_states | [seq_len, num_packed_hidden] · uint8 · Input hidden states, NvFP4-packed (uint8, 2 fp4 per byte). |
| 输入 | hidden_states_scale | [seq_len, num_fp4_hidden_blocks] · float8_e4m3fn · 快照可省 · Block-wise scale factors for hidden_states (float8). None for bf16 input. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, num_packed_hidden] · uint8 · FC1 weights, NvFP4-packed (uint8). Shape includes gate+up for SwiGLU. |
| 输入 | gemm1_weights_scale | [num_local_experts, gemm1_out_size, num_fp4_hidden_blocks] · float8_e4m3fn · Block-wise scale factors for gemm1_weights (float8). |
| 输入 | gemm1_bias | [num_local_experts, gemm1_out_size] · unknown · 快照可省 · FC1 bias (float32). Optional. |
| 输入 | gemm1_alpha | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU alpha (float32). Optional. |
| 输入 | gemm1_beta | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU beta (float32). Optional. |
| 输入 | gemm1_clamp_limit | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU clamp limit (float32). Optional. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, num_packed_intermediate] · uint8 · FC2 weights, NvFP4-packed (uint8). |
| 输入 | gemm2_weights_scale | [num_local_experts, hidden_size, num_fp4_intermediate_blocks] · float8_e4m3fn · Block-wise scale factors for gemm2_weights (float8). |
| 输入 | gemm2_bias | [num_local_experts, hidden_size] · unknown · 快照可省 · FC2 bias (float32). Optional. |
| 输入 | output1_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 activation (float32). Optional. |
| 输入 | output1_scale_gate_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 gate (float32). Optional. |
| 输入 | output2_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC2 (float32). Optional. |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in the global expert array. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · 快照可省 · Scaling factor applied to routing weights. None for some routing methods. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp4-block-scale-renormalize-naive-routing-topk8-e32-h7168-i2048"></a>

## moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp4_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=4。全体先 softmax，再取 TopK 并用入选权重之和重新归一。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP4 入口返回张量列表，快照的 output 是结果字段。

```python
def trtllm_fp4_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm1_bias, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, gemm2_weights,
    gemm2_weights_scale, gemm2_bias, output1_scale_scalar, output1_scale_gate_scalar,
    output2_scale_scalar, num_experts, top_k, n_group, topk_group, intermediate_size,
    local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type=0,
    do_finalize=True, enable_pdl=None, activation_type=ActivationType.Swiglu.value,
    per_token_scale=None, output=None, tune_max_num_tokens=8192, norm_topk_prob=True,
    routing_replay_out=None,
):
    ...
```

声明返回 `List[Tensor]`。

快照轴为 seq_len 可变（Number of tokens），num_experts=256（Total number of experts），top_k=8（Number of experts selected per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of FC1 (2 × intermediate_size for SwiGLU)），num_packed_hidden=3584（Packed hidden dimension (hidden_size // 2 for NvFP4)），num_fp4_hidden_blocks=448（Number of FP4 scale blocks along hidden_size (hidden_size // 16 for NvFP4)），num_packed_intermediate=1024（Packed intermediate dimension (intermediate_size // 2 for NvFP4)），num_fp4_intermediate_blocks=128（Number of FP4 scale blocks along intermediate_size (intermediate_size // 16 for NvFP4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · bfloat16 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · unknown · 快照可省 · Bias added to routing logits. Pass None when not used. |
| 输入 | hidden_states | [seq_len, num_packed_hidden] · uint8 · Input hidden states, NvFP4-packed (uint8, 2 fp4 per byte). |
| 输入 | hidden_states_scale | [seq_len, num_fp4_hidden_blocks] · float8_e4m3fn · 快照可省 · Block-wise scale factors for hidden_states (float8). None for bf16 input. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, num_packed_hidden] · uint8 · FC1 weights, NvFP4-packed (uint8). Shape includes gate+up for SwiGLU. |
| 输入 | gemm1_weights_scale | [num_local_experts, gemm1_out_size, num_fp4_hidden_blocks] · float8_e4m3fn · Block-wise scale factors for gemm1_weights (float8). |
| 输入 | gemm1_bias | [num_local_experts, gemm1_out_size] · unknown · 快照可省 · FC1 bias (float32). Optional. |
| 输入 | gemm1_alpha | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU alpha (float32). Optional. |
| 输入 | gemm1_beta | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU beta (float32). Optional. |
| 输入 | gemm1_clamp_limit | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU clamp limit (float32). Optional. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, num_packed_intermediate] · uint8 · FC2 weights, NvFP4-packed (uint8). |
| 输入 | gemm2_weights_scale | [num_local_experts, hidden_size, num_fp4_intermediate_blocks] · float8_e4m3fn · Block-wise scale factors for gemm2_weights (float8). |
| 输入 | gemm2_bias | [num_local_experts, hidden_size] · unknown · 快照可省 · FC2 bias (float32). Optional. |
| 输入 | output1_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 activation (float32). Optional. |
| 输入 | output1_scale_gate_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 gate (float32). Optional. |
| 输入 | output2_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC2 (float32). Optional. |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in the global expert array. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · 快照可省 · Scaling factor applied to routing weights. None for some routing methods. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp4-block-scale-renormalize-routing-topk8-e32-h7168-i2048"></a>

## moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp4_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=1。先对 logits 取 TopK，只在入选集合上算 softmax。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP4 入口返回张量列表，快照的 output 是结果字段。

```python
def trtllm_fp4_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm1_bias, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, gemm2_weights,
    gemm2_weights_scale, gemm2_bias, output1_scale_scalar, output1_scale_gate_scalar,
    output2_scale_scalar, num_experts, top_k, n_group, topk_group, intermediate_size,
    local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type=0,
    do_finalize=True, enable_pdl=None, activation_type=ActivationType.Swiglu.value,
    per_token_scale=None, output=None, tune_max_num_tokens=8192, norm_topk_prob=True,
    routing_replay_out=None,
):
    ...
```

声明返回 `List[Tensor]`。

快照轴为 seq_len 可变（Number of tokens），num_experts=256（Total number of experts），top_k=8（Number of experts selected per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of FC1 (2 × intermediate_size for SwiGLU)），num_packed_hidden=3584（Packed hidden dimension (hidden_size // 2 for NvFP4)），num_fp4_hidden_blocks=448（Number of FP4 scale blocks along hidden_size (hidden_size // 16 for NvFP4)），num_packed_intermediate=1024（Packed intermediate dimension (intermediate_size // 2 for NvFP4)），num_fp4_intermediate_blocks=128（Number of FP4 scale blocks along intermediate_size (intermediate_size // 16 for NvFP4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · bfloat16 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · unknown · 快照可省 · Bias added to routing logits. Pass None when not used. |
| 输入 | hidden_states | [seq_len, num_packed_hidden] · uint8 · Input hidden states, NvFP4-packed (uint8, 2 fp4 per byte). |
| 输入 | hidden_states_scale | [seq_len, num_fp4_hidden_blocks] · float8_e4m3fn · 快照可省 · Block-wise scale factors for hidden_states (float8). None for bf16 input. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, num_packed_hidden] · uint8 · FC1 weights, NvFP4-packed (uint8). Shape includes gate+up for SwiGLU. |
| 输入 | gemm1_weights_scale | [num_local_experts, gemm1_out_size, num_fp4_hidden_blocks] · float8_e4m3fn · Block-wise scale factors for gemm1_weights (float8). |
| 输入 | gemm1_bias | [num_local_experts, gemm1_out_size] · unknown · 快照可省 · FC1 bias (float32). Optional. |
| 输入 | gemm1_alpha | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU alpha (float32). Optional. |
| 输入 | gemm1_beta | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU beta (float32). Optional. |
| 输入 | gemm1_clamp_limit | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU clamp limit (float32). Optional. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, num_packed_intermediate] · uint8 · FC2 weights, NvFP4-packed (uint8). |
| 输入 | gemm2_weights_scale | [num_local_experts, hidden_size, num_fp4_intermediate_blocks] · float8_e4m3fn · Block-wise scale factors for gemm2_weights (float8). |
| 输入 | gemm2_bias | [num_local_experts, hidden_size] · unknown · 快照可省 · FC2 bias (float32). Optional. |
| 输入 | output1_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 activation (float32). Optional. |
| 输入 | output1_scale_gate_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 gate (float32). Optional. |
| 输入 | output2_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC2 (float32). Optional. |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in the global expert array. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · 快照可省 · Scaling factor applied to routing weights. None for some routing methods. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp4-block-scale-topk-routing-topk8-e32-h7168-i2048"></a>

## moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp4_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=5。直接对 logits 取 TopK，这份参考样例给各入选专家相等权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP4 入口返回张量列表，快照的 output 是结果字段。

```python
def trtllm_fp4_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm1_bias, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, gemm2_weights,
    gemm2_weights_scale, gemm2_bias, output1_scale_scalar, output1_scale_gate_scalar,
    output2_scale_scalar, num_experts, top_k, n_group, topk_group, intermediate_size,
    local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type=0,
    do_finalize=True, enable_pdl=None, activation_type=ActivationType.Swiglu.value,
    per_token_scale=None, output=None, tune_max_num_tokens=8192, norm_topk_prob=True,
    routing_replay_out=None,
):
    ...
```

声明返回 `List[Tensor]`。

快照轴为 seq_len 可变（Number of tokens），num_experts=256（Total number of experts），top_k=8（Number of experts selected per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of FC1 (2 × intermediate_size for SwiGLU)），num_packed_hidden=3584（Packed hidden dimension (hidden_size // 2 for NvFP4)），num_fp4_hidden_blocks=448（Number of FP4 scale blocks along hidden_size (hidden_size // 16 for NvFP4)），num_packed_intermediate=1024（Packed intermediate dimension (intermediate_size // 2 for NvFP4)），num_fp4_intermediate_blocks=128（Number of FP4 scale blocks along intermediate_size (intermediate_size // 16 for NvFP4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · bfloat16 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · unknown · 快照可省 · Bias added to routing logits. Pass None when not used. |
| 输入 | hidden_states | [seq_len, num_packed_hidden] · uint8 · Input hidden states, NvFP4-packed (uint8, 2 fp4 per byte). |
| 输入 | hidden_states_scale | [seq_len, num_fp4_hidden_blocks] · float8_e4m3fn · 快照可省 · Block-wise scale factors for hidden_states (float8). None for bf16 input. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, num_packed_hidden] · uint8 · FC1 weights, NvFP4-packed (uint8). Shape includes gate+up for SwiGLU. |
| 输入 | gemm1_weights_scale | [num_local_experts, gemm1_out_size, num_fp4_hidden_blocks] · float8_e4m3fn · Block-wise scale factors for gemm1_weights (float8). |
| 输入 | gemm1_bias | [num_local_experts, gemm1_out_size] · unknown · 快照可省 · FC1 bias (float32). Optional. |
| 输入 | gemm1_alpha | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU alpha (float32). Optional. |
| 输入 | gemm1_beta | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU beta (float32). Optional. |
| 输入 | gemm1_clamp_limit | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU clamp limit (float32). Optional. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, num_packed_intermediate] · uint8 · FC2 weights, NvFP4-packed (uint8). |
| 输入 | gemm2_weights_scale | [num_local_experts, hidden_size, num_fp4_intermediate_blocks] · float8_e4m3fn · Block-wise scale factors for gemm2_weights (float8). |
| 输入 | gemm2_bias | [num_local_experts, hidden_size] · unknown · 快照可省 · FC2 bias (float32). Optional. |
| 输入 | output1_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 activation (float32). Optional. |
| 输入 | output1_scale_gate_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 gate (float32). Optional. |
| 输入 | output2_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC2 (float32). Optional. |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in the global expert array. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · 快照可省 · Scaling factor applied to routing weights. None for some routing methods. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp4-block-scale-ds-routing-topk8-e32-h7168-i2048-ng8-kg4"></a>

## moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4

固定入口 `flashinfer.fused_moe.core.trtllm_fp4_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=2。先 sigmoid，再用 bias 后的分数选组、在入选组内选专家，以入选专家的无偏 sigmoid 分数构成路由权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP4 入口返回张量列表，快照的 output 是结果字段。

```python
def trtllm_fp4_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm1_bias, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, gemm2_weights,
    gemm2_weights_scale, gemm2_bias, output1_scale_scalar, output1_scale_gate_scalar,
    output2_scale_scalar, num_experts, top_k, n_group, topk_group, intermediate_size,
    local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type=0,
    do_finalize=True, enable_pdl=None, activation_type=ActivationType.Swiglu.value,
    per_token_scale=None, output=None, tune_max_num_tokens=8192, norm_topk_prob=True,
    routing_replay_out=None,
):
    ...
```

声明返回 `List[Tensor]`。

快照轴为 seq_len 可变（Number of tokens），num_experts=256（Total number of experts），top_k=8（Number of experts selected per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of FC1 (2 × intermediate_size for SwiGLU)），num_packed_hidden=3584（Packed hidden dimension (hidden_size // 2 for NvFP4)），num_fp4_hidden_blocks=448（Number of FP4 scale blocks along hidden_size (hidden_size // 16 for NvFP4)），num_packed_intermediate=1024（Packed intermediate dimension (intermediate_size // 2 for NvFP4)），num_fp4_intermediate_blocks=128（Number of FP4 scale blocks along intermediate_size (intermediate_size // 16 for NvFP4)），n_group=8（Number of expert groups for group routing），topk_group=4（Number of groups selected in top-k routing）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · bfloat16 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · unknown · 快照可省 · Bias added to routing logits. Pass None when not used. |
| 输入 | hidden_states | [seq_len, num_packed_hidden] · uint8 · Input hidden states, NvFP4-packed (uint8, 2 fp4 per byte). |
| 输入 | hidden_states_scale | [seq_len, num_fp4_hidden_blocks] · float8_e4m3fn · 快照可省 · Block-wise scale factors for hidden_states (float8). None for bf16 input. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, num_packed_hidden] · uint8 · FC1 weights, NvFP4-packed (uint8). Shape includes gate+up for SwiGLU. |
| 输入 | gemm1_weights_scale | [num_local_experts, gemm1_out_size, num_fp4_hidden_blocks] · float8_e4m3fn · Block-wise scale factors for gemm1_weights (float8). |
| 输入 | gemm1_bias | [num_local_experts, gemm1_out_size] · unknown · 快照可省 · FC1 bias (float32). Optional. |
| 输入 | gemm1_alpha | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU alpha (float32). Optional. |
| 输入 | gemm1_beta | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU beta (float32). Optional. |
| 输入 | gemm1_clamp_limit | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU clamp limit (float32). Optional. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, num_packed_intermediate] · uint8 · FC2 weights, NvFP4-packed (uint8). |
| 输入 | gemm2_weights_scale | [num_local_experts, hidden_size, num_fp4_intermediate_blocks] · float8_e4m3fn · Block-wise scale factors for gemm2_weights (float8). |
| 输入 | gemm2_bias | [num_local_experts, hidden_size] · unknown · 快照可省 · FC2 bias (float32). Optional. |
| 输入 | output1_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 activation (float32). Optional. |
| 输入 | output1_scale_gate_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 gate (float32). Optional. |
| 输入 | output2_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC2 (float32). Optional. |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in the global expert array. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · 快照可省 · Scaling factor applied to routing weights. None for some routing methods. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp4-block-scale-llama4-routing-topk1-e32-h7168-i2048"></a>

## moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp4_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=3。先选 Top1，再取该 expert 的 sigmoid 权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP4 入口返回张量列表，快照的 output 是结果字段。

```python
def trtllm_fp4_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm1_bias, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, gemm2_weights,
    gemm2_weights_scale, gemm2_bias, output1_scale_scalar, output1_scale_gate_scalar,
    output2_scale_scalar, num_experts, top_k, n_group, topk_group, intermediate_size,
    local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type=0,
    do_finalize=True, enable_pdl=None, activation_type=ActivationType.Swiglu.value,
    per_token_scale=None, output=None, tune_max_num_tokens=8192, norm_topk_prob=True,
    routing_replay_out=None,
):
    ...
```

声明返回 `List[Tensor]`。

快照轴为 seq_len 可变（Number of tokens），num_experts=256（Total number of experts），top_k=1（Number of experts selected per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of FC1 (2 × intermediate_size for SwiGLU)），num_packed_hidden=3584（Packed hidden dimension (hidden_size // 2 for NvFP4)），num_fp4_hidden_blocks=448（Number of FP4 scale blocks along hidden_size (hidden_size // 16 for NvFP4)），num_packed_intermediate=1024（Packed intermediate dimension (intermediate_size // 2 for NvFP4)），num_fp4_intermediate_blocks=128（Number of FP4 scale blocks along intermediate_size (intermediate_size // 16 for NvFP4)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · bfloat16 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · unknown · 快照可省 · Bias added to routing logits. Pass None when not used. |
| 输入 | hidden_states | [seq_len, num_packed_hidden] · uint8 · Input hidden states, NvFP4-packed (uint8, 2 fp4 per byte). |
| 输入 | hidden_states_scale | [seq_len, num_fp4_hidden_blocks] · float8_e4m3fn · 快照可省 · Block-wise scale factors for hidden_states (float8). None for bf16 input. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, num_packed_hidden] · uint8 · FC1 weights, NvFP4-packed (uint8). Shape includes gate+up for SwiGLU. |
| 输入 | gemm1_weights_scale | [num_local_experts, gemm1_out_size, num_fp4_hidden_blocks] · float8_e4m3fn · Block-wise scale factors for gemm1_weights (float8). |
| 输入 | gemm1_bias | [num_local_experts, gemm1_out_size] · unknown · 快照可省 · FC1 bias (float32). Optional. |
| 输入 | gemm1_alpha | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU alpha (float32). Optional. |
| 输入 | gemm1_beta | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU beta (float32). Optional. |
| 输入 | gemm1_clamp_limit | [num_local_experts] · unknown · 快照可省 · Per-expert SwiGLU clamp limit (float32). Optional. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, num_packed_intermediate] · uint8 · FC2 weights, NvFP4-packed (uint8). |
| 输入 | gemm2_weights_scale | [num_local_experts, hidden_size, num_fp4_intermediate_blocks] · float8_e4m3fn · Block-wise scale factors for gemm2_weights (float8). |
| 输入 | gemm2_bias | [num_local_experts, hidden_size] · unknown · 快照可省 · FC2 bias (float32). Optional. |
| 输入 | output1_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 activation (float32). Optional. |
| 输入 | output1_scale_gate_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC1 gate (float32). Optional. |
| 输入 | output2_scale_scalar | [num_local_experts] · float32 · 快照可省 · Per-expert output scale for FC2 (float32). Optional. |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in the global expert array. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · 快照可省 · Scaling factor applied to routing weights. None for some routing methods. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp8-block-scale-default-routing-topk8-e32-h7168-i2048"></a>

## moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp8_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=0。全体 logits 做 softmax，再取 TopK，保留全体归一化后的选中权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP8 入口在 do_finalize=True 时返回 result[0] 张量，False 时保留结果列表。

```python
def trtllm_fp8_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm2_weights, gemm2_weights_scale, num_experts, top_k, n_group,
    topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor,
    routing_method_type=0, use_shuffled_weight=False, weight_layout=0, do_finalize=True,
    enable_pdl=None, tune_max_num_tokens=8192,
    fp8_quantization_type=Fp8QuantizationType.DeepSeekFp8,
    activation_type=ActivationType.Swiglu.value, norm_topk_prob=True, routing_replay_out=None,
    gemm1_alpha=None, gemm1_beta=None, gemm1_clamp_limit=None, output=None,
):
    ...
```

声明返回 `Union[List[Tensor], Tensor]`。

快照轴为 seq_len 可变（Sequence length (number of tokens)），num_experts=256（Total number of experts），top_k=8（Number of experts to route to per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of the first GEMM (W13). Should be 2 * intermediate_size），num_hidden_blocks=56（Number of quantized blocks along the hidden_size dimension (block_size=128)），num_intermediate_blocks=16（Number of quantized blocks along the intermediate_size dimension (block_size=128)），num_gemm1_out_blocks=32（Number of quantized blocks along the gemm1_out_size dimension (block_size=128)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · float32 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · bfloat16 · 快照可省 · Bias added to logits before routing. Pass None for no bias. |
| 输入 | hidden_states | [seq_len, hidden_size] · float8_e4m3fn · Input hidden states tensor (FP8 quantized). |
| 输入 | hidden_states_scale | [num_hidden_blocks, seq_len] · float32 · Block-wise scaling factors for hidden states. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, hidden_size] · float8_e4m3fn · First GEMM weights for all local experts (gate and up projections). |
| 输入 | gemm1_weights_scale | [num_local_experts, num_gemm1_out_blocks, num_hidden_blocks] · float32 · Block-wise scaling factors for first GEMM weights. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, intermediate_size] · float8_e4m3fn · Second GEMM weights for all local experts (down projection). |
| 输入 | gemm2_weights_scale | [num_local_experts, num_hidden_blocks, num_intermediate_blocks] · float32 · Block-wise scaling factors for second GEMM weights. |
| 输入 | top_k | shape:null · int32 · Number of experts to route to per token. · 调用形参 int |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in global expert space. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · Scaling factor applied to routing weights. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp8-block-scale-renormalize-naive-routing-topk8-e32-h7168-i2048"></a>

## moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp8_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=4。全体先 softmax，再取 TopK 并用入选权重之和重新归一。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP8 入口在 do_finalize=True 时返回 result[0] 张量，False 时保留结果列表。

```python
def trtllm_fp8_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm2_weights, gemm2_weights_scale, num_experts, top_k, n_group,
    topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor,
    routing_method_type=0, use_shuffled_weight=False, weight_layout=0, do_finalize=True,
    enable_pdl=None, tune_max_num_tokens=8192,
    fp8_quantization_type=Fp8QuantizationType.DeepSeekFp8,
    activation_type=ActivationType.Swiglu.value, norm_topk_prob=True, routing_replay_out=None,
    gemm1_alpha=None, gemm1_beta=None, gemm1_clamp_limit=None, output=None,
):
    ...
```

声明返回 `Union[List[Tensor], Tensor]`。

快照轴为 seq_len 可变（Sequence length (number of tokens)），num_experts=256（Total number of experts），top_k=8（Number of experts to route to per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of the first GEMM (W13). Should be 2 * intermediate_size），num_hidden_blocks=56（Number of quantized blocks along the hidden_size dimension (block_size=128)），num_intermediate_blocks=16（Number of quantized blocks along the intermediate_size dimension (block_size=128)），num_gemm1_out_blocks=32（Number of quantized blocks along the gemm1_out_size dimension (block_size=128)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · float32 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · bfloat16 · 快照可省 · Bias added to logits before routing. Pass None for no bias. |
| 输入 | hidden_states | [seq_len, hidden_size] · float8_e4m3fn · Input hidden states tensor (FP8 quantized). |
| 输入 | hidden_states_scale | [num_hidden_blocks, seq_len] · float32 · Block-wise scaling factors for hidden states. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, hidden_size] · float8_e4m3fn · First GEMM weights for all local experts (gate and up projections). |
| 输入 | gemm1_weights_scale | [num_local_experts, num_gemm1_out_blocks, num_hidden_blocks] · float32 · Block-wise scaling factors for first GEMM weights. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, intermediate_size] · float8_e4m3fn · Second GEMM weights for all local experts (down projection). |
| 输入 | gemm2_weights_scale | [num_local_experts, num_hidden_blocks, num_intermediate_blocks] · float32 · Block-wise scaling factors for second GEMM weights. |
| 输入 | top_k | shape:null · int32 · Number of experts to route to per token. · 调用形参 int |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in global expert space. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · Scaling factor applied to routing weights. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp8-block-scale-renormalize-routing-topk8-e32-h7168-i2048"></a>

## moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp8_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=1。先对 logits 取 TopK，只在入选集合上算 softmax。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP8 入口在 do_finalize=True 时返回 result[0] 张量，False 时保留结果列表。

```python
def trtllm_fp8_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm2_weights, gemm2_weights_scale, num_experts, top_k, n_group,
    topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor,
    routing_method_type=0, use_shuffled_weight=False, weight_layout=0, do_finalize=True,
    enable_pdl=None, tune_max_num_tokens=8192,
    fp8_quantization_type=Fp8QuantizationType.DeepSeekFp8,
    activation_type=ActivationType.Swiglu.value, norm_topk_prob=True, routing_replay_out=None,
    gemm1_alpha=None, gemm1_beta=None, gemm1_clamp_limit=None, output=None,
):
    ...
```

声明返回 `Union[List[Tensor], Tensor]`。

快照轴为 seq_len 可变（Sequence length (number of tokens)），num_experts=256（Total number of experts），top_k=8（Number of experts to route to per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of the first GEMM (W13). Should be 2 * intermediate_size），num_hidden_blocks=56（Number of quantized blocks along the hidden_size dimension (block_size=128)），num_intermediate_blocks=16（Number of quantized blocks along the intermediate_size dimension (block_size=128)），num_gemm1_out_blocks=32（Number of quantized blocks along the gemm1_out_size dimension (block_size=128)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · float32 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · bfloat16 · 快照可省 · Bias added to logits before routing. Pass None for no bias. |
| 输入 | hidden_states | [seq_len, hidden_size] · float8_e4m3fn · Input hidden states tensor (FP8 quantized). |
| 输入 | hidden_states_scale | [num_hidden_blocks, seq_len] · float32 · Block-wise scaling factors for hidden states. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, hidden_size] · float8_e4m3fn · First GEMM weights for all local experts (gate and up projections). |
| 输入 | gemm1_weights_scale | [num_local_experts, num_gemm1_out_blocks, num_hidden_blocks] · float32 · Block-wise scaling factors for first GEMM weights. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, intermediate_size] · float8_e4m3fn · Second GEMM weights for all local experts (down projection). |
| 输入 | gemm2_weights_scale | [num_local_experts, num_hidden_blocks, num_intermediate_blocks] · float32 · Block-wise scaling factors for second GEMM weights. |
| 输入 | top_k | shape:null · int32 · Number of experts to route to per token. · 调用形参 int |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in global expert space. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · Scaling factor applied to routing weights. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp8-block-scale-topk-routing-topk8-e32-h7168-i2048"></a>

## moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp8_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=5。直接对 logits 取 TopK，这份参考样例给各入选专家相等权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP8 入口在 do_finalize=True 时返回 result[0] 张量，False 时保留结果列表。

```python
def trtllm_fp8_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm2_weights, gemm2_weights_scale, num_experts, top_k, n_group,
    topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor,
    routing_method_type=0, use_shuffled_weight=False, weight_layout=0, do_finalize=True,
    enable_pdl=None, tune_max_num_tokens=8192,
    fp8_quantization_type=Fp8QuantizationType.DeepSeekFp8,
    activation_type=ActivationType.Swiglu.value, norm_topk_prob=True, routing_replay_out=None,
    gemm1_alpha=None, gemm1_beta=None, gemm1_clamp_limit=None, output=None,
):
    ...
```

声明返回 `Union[List[Tensor], Tensor]`。

快照轴为 seq_len 可变（Sequence length (number of tokens)），num_experts=256（Total number of experts），top_k=8（Number of experts to route to per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of the first GEMM (W13). Should be 2 * intermediate_size），num_hidden_blocks=56（Number of quantized blocks along the hidden_size dimension (block_size=128)），num_intermediate_blocks=16（Number of quantized blocks along the intermediate_size dimension (block_size=128)），num_gemm1_out_blocks=32（Number of quantized blocks along the gemm1_out_size dimension (block_size=128)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · float32 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · bfloat16 · 快照可省 · Bias added to logits before routing. Pass None for no bias. |
| 输入 | hidden_states | [seq_len, hidden_size] · float8_e4m3fn · Input hidden states tensor (FP8 quantized). |
| 输入 | hidden_states_scale | [num_hidden_blocks, seq_len] · float32 · Block-wise scaling factors for hidden states. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, hidden_size] · float8_e4m3fn · First GEMM weights for all local experts (gate and up projections). |
| 输入 | gemm1_weights_scale | [num_local_experts, num_gemm1_out_blocks, num_hidden_blocks] · float32 · Block-wise scaling factors for first GEMM weights. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, intermediate_size] · float8_e4m3fn · Second GEMM weights for all local experts (down projection). |
| 输入 | gemm2_weights_scale | [num_local_experts, num_hidden_blocks, num_intermediate_blocks] · float32 · Block-wise scaling factors for second GEMM weights. |
| 输入 | top_k | shape:null · int32 · Number of experts to route to per token. · 调用形参 int |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in global expert space. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · Scaling factor applied to routing weights. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp8-block-scale-ds-routing-topk8-ng8-kg4-e32-h7168-i2048"></a>

## moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp8_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=2。先 sigmoid，再用 bias 后的分数选组、在入选组内选专家，以入选专家的无偏 sigmoid 分数构成路由权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP8 入口在 do_finalize=True 时返回 result[0] 张量，False 时保留结果列表。

```python
def trtllm_fp8_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm2_weights, gemm2_weights_scale, num_experts, top_k, n_group,
    topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor,
    routing_method_type=0, use_shuffled_weight=False, weight_layout=0, do_finalize=True,
    enable_pdl=None, tune_max_num_tokens=8192,
    fp8_quantization_type=Fp8QuantizationType.DeepSeekFp8,
    activation_type=ActivationType.Swiglu.value, norm_topk_prob=True, routing_replay_out=None,
    gemm1_alpha=None, gemm1_beta=None, gemm1_clamp_limit=None, output=None,
):
    ...
```

声明返回 `Union[List[Tensor], Tensor]`。

快照轴为 seq_len 可变（Sequence length (number of tokens)），num_experts=256（Total number of experts），top_k=8（Number of experts to route to per token），n_group=8（Number of expert groups for group routing），topk_group=4（Number of groups to select for top-k routing），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of the first GEMM (W13). Should be 2 * intermediate_size），num_hidden_blocks=56（Number of quantized blocks along the hidden_size dimension (block_size=128)），num_intermediate_blocks=16（Number of quantized blocks along the intermediate_size dimension (block_size=128)），num_gemm1_out_blocks=32（Number of quantized blocks along the gemm1_out_size dimension (block_size=128)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · float32 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · bfloat16 · Bias tensor for routing. Pass all zeros for no bias. |
| 输入 | hidden_states | [seq_len, hidden_size] · float8_e4m3fn · Input hidden states tensor (FP8 quantized). |
| 输入 | hidden_states_scale | [num_hidden_blocks, seq_len] · float32 · Block-wise scaling factors for hidden states. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, hidden_size] · float8_e4m3fn · First GEMM weights for all local experts (gate and up projections). |
| 输入 | gemm1_weights_scale | [num_local_experts, num_gemm1_out_blocks, num_hidden_blocks] · float32 · Block-wise scaling factors for first GEMM weights. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, intermediate_size] · float8_e4m3fn · Second GEMM weights for all local experts (down projection). |
| 输入 | gemm2_weights_scale | [num_local_experts, num_hidden_blocks, num_intermediate_blocks] · float32 · Block-wise scaling factors for second GEMM weights. |
| 输入 | top_k | shape:null · int32 · Number of experts to route to per token (DeepSeek-V3 uses 8). · 调用形参 int |
| 输入 | n_group | shape:null · int32 · Number of expert groups (DeepSeek-V3 uses 8). · 调用形参 Optional[int] |
| 输入 | topk_group | shape:null · int32 · Number of groups to keep after group-level top-k (DeepSeek-V3 uses 4). · 调用形参 Optional[int] |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in global expert space. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · Scaling factor for routing weights. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="fi-trace-moe-fp8-block-scale-llama4-routing-topk1-e32-h7168-i2048"></a>

## moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048

固定入口 `flashinfer.fused_moe.core.trtllm_fp8_block_scale_moe`（FlashInfer 0cb2bc9b）。routing_method_type=3。先选 Top1，再取该 expert 的 sigmoid 权重。本工况总专家数与本 rank 的本地专家数分别看 num_experts、num_local_experts。FP8 入口在 do_finalize=True 时返回 result[0] 张量，False 时保留结果列表。

```python
def trtllm_fp8_block_scale_moe(
    routing_logits, routing_bias, hidden_states, hidden_states_scale, gemm1_weights,
    gemm1_weights_scale, gemm2_weights, gemm2_weights_scale, num_experts, top_k, n_group,
    topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor,
    routing_method_type=0, use_shuffled_weight=False, weight_layout=0, do_finalize=True,
    enable_pdl=None, tune_max_num_tokens=8192,
    fp8_quantization_type=Fp8QuantizationType.DeepSeekFp8,
    activation_type=ActivationType.Swiglu.value, norm_topk_prob=True, routing_replay_out=None,
    gemm1_alpha=None, gemm1_beta=None, gemm1_clamp_limit=None, output=None,
):
    ...
```

声明返回 `Union[List[Tensor], Tensor]`。

快照轴为 seq_len 可变（Sequence length (number of tokens)），num_experts=256（Total number of experts），top_k=1（Number of experts to route to per token），num_local_experts=32（Number of local experts），hidden_size=7168（Hidden dimension size），intermediate_size=2048（MoE intermediate layer size），gemm1_out_size=4096（Output size of the first GEMM (W13). Should be 2 * intermediate_size），num_hidden_blocks=56（Number of quantized blocks along the hidden_size dimension (block_size=128)），num_intermediate_blocks=16（Number of quantized blocks along the intermediate_size dimension (block_size=128)），num_gemm1_out_blocks=32（Number of quantized blocks along the gemm1_out_size dimension (block_size=128)）。

| 角色 | 字段 | 本例 shape、dtype 与含义 |
| --- | --- | --- |
| 输入 | routing_logits | [seq_len, num_experts] · float32 · Routing logits for expert selection. |
| 输入 | routing_bias | [num_experts] · bfloat16 · 快照可省 · Bias added to logits before routing. Pass None for no bias. |
| 输入 | hidden_states | [seq_len, hidden_size] · float8_e4m3fn · Input hidden states tensor (FP8 quantized). |
| 输入 | hidden_states_scale | [num_hidden_blocks, seq_len] · float32 · Block-wise scaling factors for hidden states. |
| 输入 | gemm1_weights | [num_local_experts, gemm1_out_size, hidden_size] · float8_e4m3fn · First GEMM weights for all local experts (gate and up projections). |
| 输入 | gemm1_weights_scale | [num_local_experts, num_gemm1_out_blocks, num_hidden_blocks] · float32 · Block-wise scaling factors for first GEMM weights. |
| 输入 | gemm2_weights | [num_local_experts, hidden_size, intermediate_size] · float8_e4m3fn · Second GEMM weights for all local experts (down projection). |
| 输入 | gemm2_weights_scale | [num_local_experts, num_hidden_blocks, num_intermediate_blocks] · float32 · Block-wise scaling factors for second GEMM weights. |
| 输入 | top_k | shape:null · int32 · Number of experts to route to per token. · 调用形参 int |
| 输入 | local_expert_offset | shape:null · int32 · Offset of local experts in global expert space. · 调用形参 int |
| 输入 | routed_scaling_factor | shape:null · float32 · Scaling factor applied to routing weights. · 调用形参 Optional[float] |
| 输出 | output | [seq_len, hidden_size] · bfloat16 · Final MoE output tensor. |

<a id="sm120-source-moe-input"></a>

## INT32 路由的验收要同时检查哪些输出

原 RTX PRO 5000 路径用 topk_ids[T,8]，E=256，−1 表示空槽，输出包括专家前缀、分组 GEMM 尺寸、blockscale offsets 与 a_map/c_map。对每个有效原槽 i 核 a_map[c_map[i]]==i/8（整数商），另按专家比较无序 token 多重集，允许原子调度改变同专家的排列。不同章节的 48/72 GB 卡容标签须回到各自实验；此例的 INT32 scatter 无 MMA 或集群指令的硬件覆盖含义。

<a id="sm120-source-moe-dispatch"></a>

## topk_length 在 32768 两侧使用哪种 histogram

该版 graph 捕获路径用 load_inline 的 CUDA C++。T×8≤32768 走单 CTA 1024 线程，大于该值走两个 8 CTA×1024 线程 kernel。早期 128 线程私有计数约 66 KB，改为 256 个 32 位 shared 计数后减少合并；当时的 CuTe 调用捕获到空图，不能据此外推所有 DSL 版本。T=6144，V6 graph 28.70 µs，对照 vLLM graph 34.85 µs；其 25.98+17.25=43.23 µs 是 NCU 两个 kernel 的另一窗口。V4 全局原子方案回退，V5 int4 加载仅写过、未验证。

<a id="sm120-source-moe-offsets"></a>

## 如何让 a_map 与 c_map 使用同一次 rank

V7 把 0–255 留给专家计数，256 给 arrival，257 给 ntok，258 起放 8×256 个 CTA/expert base。scatter 的 local_rank 用 shared atomicAdd，global_rank=base[cta,e]+local_rank，再以同一个 rank 写 a_map 与 c_map。T=6144，V6→V7 graph 28.70→24.62 µs，缩短约 14.2%。排序方案若分别沿竞态顺序与稳定排序写两个 map，会破坏 roundtrip。

<a id="sm120-source-moe-hist"></a>

## 四份直方图为何让可发射 warp 增加、总时长却接近不变

V9 的副本索引为 warp_id & 3，先分别累加，再将四项合回 local_cnts[e]；4×256×4 B=4 KiB，加合并缓冲 1 KiB。四份逻辑数组不是四组互不冲突的物理 bank，32 个硬件 bank 与 256 个专家也是不同量。Eligible warps/scheduler 0.31→0.47，warp cycles/issued instruction 49.33→44.11，issued instructions 多 19.8%，Barrier 仍约 45%；graph 24.62→24.61 µs。

<a id="sm120-source-moe-tradeoffs"></a>

## Warp 聚合、排序、提前退出各在哪个量上退化

T=6144 的试验中，V8 聚合同 warp 少量重复 key 后，wavefront 比率 68.52%→68.57%，耗时 30.65 µs。V10 让 a_map 连续却使 c_map 分散，issued instructions 101888→590288，未合并 sectors 41083→42996，耗时 34.83 µs。V11-A 让 warp 1–31 在首个 barrier 后退出，occupancy 64.59%→20.77%，long scoreboard 48.42%，耗时 30.78 µs。老 NCU 的规则估计不能相加推导收益；16/32 CTA、另拆 histogram 和混合重构均未验收。已测 T 集含 1 到 6144 的十二个离散值，并非该区间的每个整数。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50005-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[BF16 MoE 的分数、舍入与合并](E50004-bf16-moe-routing-and-rounding.md) · [Grouped GEMM 的 tile 坐标和有效行](E50006-grouped-gemm-tiles-and-mask.md) · [FP8、FP4 与分组 GEMM 的缩放轴](E50007-quantized-gemm-scale-contracts.md)
