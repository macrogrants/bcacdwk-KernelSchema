# 递推算子的序列边界与 state 写回



<a id="gdn-conv-mtp-bf16-state-bf16"></a>

## gdn_conv_mtp_bf16_state_bf16

先更新卷积上下文并处理门控，再做逐 token recurrent state 更新；MTP 需比较输出与所有合同要求的状态写回。 调用定位到 solution.py 第 2149 行；_EXT.gdn_forward@2168。参考位置 reference.py:81。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-gdn-conv-mtp-bf16-state-bf16"></a>

**输入和输出控制。** 令 accepted=2，使卷积历史取 accepted−1 的偏移。逐步更新卷积缓存与 QKV，随后核每个 token 的 recurrent 输出和对应 state。通过交换两组历史槽可检出错误使用第 0 槽。

此题参考 按该 forward 的分支返回结果，验收同时检查原位输出和状态。传参顺序为 `mixed_qkv, conv_state, conv_weight, a, b, A_log, dt_bias, state_indices, cu_seqlens, num_accepted_tokens, state, output_gate, norm_weight, out, scale, norm_eps, output_gate_activation`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16`，参考 `reference.py` 第 81–104 行，SHA-256 `12cf1f64a50b4d1d2765aeb32168b9d2a4506450883622380fefeeb7dce6f4cc`。

候选正常入口 `candidate/solution.py`:2149，连接到 `_EXT.gdn_forward@2168；torch.zeros_like@2155`。构建入口 `solution.py:2124`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-conv-mtp-bf16-state-bf16)

<a id="gdn-conv-mtp-bf16-state-fp32"></a>

## gdn_conv_mtp_bf16_state_fp32

先更新卷积上下文并处理门控，再做逐 token recurrent state 更新；MTP 需比较输出与所有合同要求的状态写回。 调用定位到 solution.py 第 50 行；self._conv@64。参考位置 reference.py:81。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-gdn-conv-mtp-bf16-state-fp32"></a>

**输入和输出控制。** 令 accepted=2，使卷积历史取 accepted−1 的偏移。逐步更新卷积缓存与 QKV，随后核每个 token 的 recurrent 输出和对应 state。通过交换两组历史槽可检出错误使用第 0 槽。

此题参考 按该 forward 的分支返回结果，验收同时检查原位输出和状态。传参顺序为 `mixed_qkv, conv_state, conv_weight, a, b, A_log, dt_bias, state_indices, cu_seqlens, num_accepted_tokens, state, output_gate, norm_weight, out, scale, norm_eps, output_gate_activation`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_fp32`，参考 `reference.py` 第 81–104 行，SHA-256 `12cf1f64a50b4d1d2765aeb32168b9d2a4506450883622380fefeeb7dce6f4cc`。

候选正常入口 `candidate/solution.py`:50，连接到 `self._conv@64；self._post@72；torch.empty_like@57；state_indices.size@67`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="gdn-decode-core-bf16-state-fp32"></a>

## gdn_decode_core_bf16_state_fp32

单步更新 FP32 recurrent state 并导出当前输出；门控、归一化和 state buffer 的别名须一起核。 调用定位到 solution.py 第 1150 行；self._cache.get@1157。参考位置 reference.py:7。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-gdn-decode-core-bf16-state-fp32"></a>

**输入和输出控制。** 在有两条有效 slot 的单步输入分别初始化不同 state，比较卷积历史、门控输出和更新后的 state。仅比较 out 会漏掉下一 token 才会暴露的状态错写。

此题参考 原位写缓冲区，返回 None。传参顺序为 `qkvz, ba, conv_weight, conv_state, A_log, dt_bias, state, norm_weight, out, metadata`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_decode_core_bf16_state_fp32`，参考 `reference.py` 第 7–45 行，SHA-256 `fa6eae99749c61fbafa39241cc8179e0a2a2aab4d4a9fb47469d5eb5a86c210f`。

候选正常入口 `candidate/solution.py`:1150，连接到 `self._cache.get@1157；self._prepare@1159；self._fastrun@1164；self._fn@1166；_raw_stream@1162`。构建入口 `solution.py:1040`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-decode-core-bf16-state-fp32)

<a id="gdn-postconv-mtp-bf16-state-bf16"></a>

## gdn_postconv_mtp_bf16_state_bf16

使用已经过卷积的输入，展开 head 映射并做门控/衰减更新，比较输出和指定精度的持久 state。 调用定位到 solution.py 第 94 行；_RUN@114。参考位置 reference.py:8。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-gdn-postconv-mtp-bf16-state-bf16"></a>

**输入和输出控制。** 每段有效 token 数为 1–8，接受长度从 1 起，在原 slot 表按 accepted−1 选旧 state。构造含无效 slot 和正 slot 的输入，逐 token 核输出及正目标 slot 写回；保留一份原始 state 以发现误覆写。

此题参考 返回 `out`。传参顺序为 `mixed_qkv, a, b, A_log, dt_bias, state_indices, cu_seqlens, num_accepted_tokens, state, output_gate, norm_weight, out, scale, norm_eps, output_gate_activation`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_postconv_mtp_bf16_state_bf16`，参考 `reference.py` 第 8–49 行，SHA-256 `2e666718374240641846e55d4e651ef3980dfb0d9e398d51cc32d814f246aa24`。

候选正常入口 `candidate/solution.py`:94，连接到 `_RUN@114；torch.empty_like@113`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-postconv-mtp-bf16-state-bf16)

<a id="gdn-postconv-mtp-bf16-state-fp32"></a>

## gdn_postconv_mtp_bf16_state_fp32

使用已经过卷积的输入，展开 head 映射并做门控/衰减更新，比较输出和指定精度的持久 state。 调用定位到 solution.py 第 48 行；self._post@55。参考位置 reference.py:8。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-gdn-postconv-mtp-bf16-state-fp32"></a>

**输入和输出控制。** 每段有效 token 数为 1–8，接受长度从 1 起，在原 slot 表按 accepted−1 选旧 state。构造含无效 slot 和正 slot 的输入，逐 token 核输出及正目标 slot 写回；保留一份原始 state 以发现误覆写。

此题参考 返回 `out`。传参顺序为 `mixed_qkv, a, b, A_log, dt_bias, state_indices, cu_seqlens, num_accepted_tokens, state, output_gate, norm_weight, out, scale, norm_eps, output_gate_activation`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_postconv_mtp_bf16_state_fp32`，参考 `reference.py` 第 8–49 行，SHA-256 `2e666718374240641846e55d4e651ef3980dfb0d9e398d51cc32d814f246aa24`。

候选正常入口 `candidate/solution.py`:48，连接到 `self._post@55；torch.empty_like@54`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="gdn-prefill-bf16-state-bf16"></a>

## gdn_prefill_bf16_state_bf16

沿每段 token 的递推作为 oracle，按序列边界和初始 state 比对每个 token 输出以及最终 state；存储精度依该题。 调用定位到 solution.py 第 52 行；ext.gdn_forward@66。参考位置 reference.py:35。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-gdn-prefill-bf16-state-bf16"></a>

**输入和输出控制。** 令两条序列带不同 initial_state，按 cu_seqlens 逐条做递推。先比较所有 token，再比较 final_state；含尾块的输入尤其容易揭出 padding 改写了最后状态。

此题参考 返回 `(out, final if output_final_state else None)`。传参顺序为 `q, k, v, g, beta, initial_state, output_final_state, cu_seqlens, chunk_indices, chunk_offsets, use_qk_l2norm_in_kernel, core_attn_out`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_prefill_bf16_state_bf16`，参考 `reference.py` 第 35–42 行，SHA-256 `ded1bb5b4f21c1fe4701b2cac1e6646b59241b22b901e64ce91732cc8b51437e`。

候选正常入口 `candidate/solution.py`:52，连接到 `ext.gdn_forward@66；_get_ext@55；torch.tensor@60；torch.stack@63；torch.zeros@64；torch.arange@65`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-prefill-bf16-state-bf16)

<a id="gdn-prefill-bf16-state-fp32"></a>

## gdn_prefill_bf16_state_fp32

沿每段 token 的递推作为 oracle，按序列边界和初始 state 比对每个 token 输出以及最终 state；存储精度依该题。 调用定位到 solution.py 第 31 行；_device_facts@65。参考位置 reference.py:35。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-gdn-prefill-bf16-state-fp32"></a>

**输入和输出控制。** 令两条序列带不同 initial_state，按 cu_seqlens 逐条做递推。先比较所有 token，再比较 final_state；含尾块的输入尤其容易揭出 padding 改写了最后状态。

此题参考 返回 `(out, final if output_final_state else None)`。传参顺序为 `q, k, v, g, beta, initial_state, output_final_state, cu_seqlens, chunk_indices, chunk_offsets, use_qk_l2norm_in_kernel, core_attn_out`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_prefill_bf16_state_fp32`，参考 `reference.py` 第 35–42 行，SHA-256 `ded1bb5b4f21c1fe4701b2cac1e6646b59241b22b901e64ce91732cc8b51437e`。

候选正常入口 `candidate/solution.py`:31，连接到 `_device_facts@65；initial_state.contiguous@49；torch.empty_like@55；torch.cuda.current_stream@78；output.unsqueeze@121；torch.empty@70；cu_seqlens.contiguous@72；tvm_ffi.use_torch_stream@79；chunk_gated_delta_rule_gdn_cp_sm100@102；_noncp@118；_copy_tensor@123；g.squeeze@47；beta.squeeze@48；cu_seqlens.numel@64；x.squeeze@46`。构建入口 `runtime.py:131`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="kda-raw-prefill-state-bf16"></a>

## kda_raw_prefill_state_bf16

从原始门控输入开始计算 KDA 的分段递推并写回最终状态，评测须含前处理和状态更新。 调用定位到 solution.py 第 28 行；_kda_plan@107。参考位置 reference.py:44。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

[返回 GPU Wiki 目录](../../README.md#by-problem)

<a id="acceptance-kda-raw-prefill-state-bf16"></a>

**输入和输出控制。** 比较 output 和被原位更新的 initial_state；打开 checkpoint_every_n_tokens 后另查每个 checkpoint。改变最后不足一个块的长度，有助于发现状态提前写回。

此题参考 返回 `(*pair, state_checkpoints) if checkpoint_every_n_tokens else pair`。传参顺序为 `q, k, v, g, beta, A_log, dt_bias, scale, initial_state, output_final_state, use_qk_l2norm_in_kernel, use_gate_in_kernel, lower_bound, cu_seqlens, beta_is_logit, output, state_checkpoints, checkpoint_cu_starts, checkpoint_every_n_tokens`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/kda_raw_prefill_state_bf16`，参考 `reference.py` 第 44–54 行，SHA-256 `a90d8f2dc1efd69c2b877b66f6d1ccc0a4ec3134195f457d64a161285a8783aa`。

候选正常入口 `candidate/solution.py`:28，连接到 `_kda_plan@107；_kda_entry@179；torch.cuda.current_stream@98；torch.cuda.get_device_capability@56；torch.empty_like@83；output.is_contiguous@84；torch.empty@87；cu_seqlens.numel@97；torch.cuda.get_device_properties@100；tvm_ffi.use_torch_stream@125；t.is_contiguous@59；state_checkpoints.is_contiguous@79；checkpoint_cu_starts.is_contiguous@80；beta.is_contiguous@85；beta.data_ptr@85`。构建入口 `runtime.py:27`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。
