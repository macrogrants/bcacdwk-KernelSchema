# GDN 与 KDA · 当前输出之外要保存什么

用两条请求和不同 initial_state，先在独立副本逐 token 递推，再核所有输出和最终 state。卷积辅助状态、slot 映射、可选 checkpoints 与最后输出属于不同对象。遇到 MTP，分别改 accepted 长度与写回 slot；遇到 prefill，另跑一个有尾块的长度。

**受众和回源。** 这是原算子包用户可用的合同摘要，人工输入可自行构造。下文参考位置相对 `kernel_wiki/aka-cuda-operators-20261030/operators/`，固定树 `448ab852500e244b07dff024418c27e6d097f320`。原输入、原始时长和部署字段仍在原权限位置。

<a id="gdn-conv-mtp-bf16-state-bf16"></a> <a id="acceptance-gdn-conv-mtp-bf16-state-bf16"></a> **`gdn_conv_mtp_bf16_state_bf16`**。卷积历史以 accepted−1 为偏移恢复，更新卷积缓存与 QKV，再进入 postconv 递推。最终状态存为 BF16；对照需要保留旧卷积槽。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-conv-mtp-bf16-state-bf16)

原包 `linear_attention/gdn_conv_mtp_bf16_state_bf16/problem/reference.py:81`，候选 `solution.py:2149` → `_EXT.gdn_forward@2168；torch.zeros_like@2155`。

<a id="gdn-conv-mtp-bf16-state-fp32"></a> <a id="acceptance-gdn-conv-mtp-bf16-state-fp32"></a> **`gdn_conv_mtp_bf16_state_fp32`**。卷积历史以 accepted−1 为偏移恢复，更新卷积缓存与 QKV，再进入 postconv 递推。最终状态存为 FP32；对照需要保留旧卷积槽。 原采样验收。

原包 `linear_attention/gdn_conv_mtp_bf16_state_fp32/problem/reference.py:81`，候选 `solution.py:50` → `self._conv@64；self._post@72；torch.empty_like@57；state_indices.size@67`。

<a id="gdn-decode-core-bf16-state-fp32"></a> <a id="acceptance-gdn-decode-core-bf16-state-fp32"></a> **`gdn_decode_core_bf16_state_fp32`**。单步更新卷积历史与 FP32 recurrent state，给不同 slot 放不同初值，同时验 gate、输出、下一步能读到的 state。 原位写指定输出，返回 None。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-decode-core-bf16-state-fp32)

原包 `linear_attention/gdn_decode_core_bf16_state_fp32/problem/reference.py:7`，候选 `solution.py:1150` → `self._cache.get@1157；self._prepare@1159；self._fastrun@1164；self._fn@1166；_raw_stream@1162`。

<a id="gdn-postconv-mtp-bf16-state-bf16"></a> <a id="acceptance-gdn-postconv-mtp-bf16-state-bf16"></a> **`gdn_postconv_mtp_bf16_state_bf16`**。输入已经过卷积。该参考筛 1–8 个有效 token、正 accepted 和正的源 slot，再按 step 只写正目标 slot；state 以 BF16 保存。 返回输出 tensor。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-postconv-mtp-bf16-state-bf16)

原包 `linear_attention/gdn_postconv_mtp_bf16_state_bf16/problem/reference.py:8`，候选 `solution.py:94` → `_RUN@114；torch.empty_like@113`。

<a id="gdn-postconv-mtp-bf16-state-fp32"></a> <a id="acceptance-gdn-postconv-mtp-bf16-state-fp32"></a> **`gdn_postconv_mtp_bf16_state_fp32`**。输入已经过卷积。该参考筛 1–8 个有效 token、正 accepted 和正的源 slot，再按 step 只写正目标 slot；state 以 FP32 保存。 返回输出 tensor。 原采样验收。

原包 `linear_attention/gdn_postconv_mtp_bf16_state_fp32/problem/reference.py:8`，候选 `solution.py:48` → `self._post@55；torch.empty_like@54`。

<a id="gdn-prefill-bf16-state-bf16"></a> <a id="acceptance-gdn-prefill-bf16-state-bf16"></a> **`gdn_prefill_bf16_state_bf16`**。按 cu_seqlens 的每段从 initial_state 递推，use_qk_l2norm_in_kernel 控制 Q/K 归一；返回的 final state 由 output_final_state 控制，存储精度是 BF16。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#gdn-prefill-bf16-state-bf16)

原包 `linear_attention/gdn_prefill_bf16_state_bf16/problem/reference.py:35`，候选 `solution.py:52` → `ext.gdn_forward@66；_get_ext@55；torch.tensor@60；torch.stack@63；torch.zeros@64；torch.arange@65`。

<a id="gdn-prefill-bf16-state-fp32"></a> <a id="acceptance-gdn-prefill-bf16-state-fp32"></a> **`gdn_prefill_bf16_state_fp32`**。按 cu_seqlens 的每段从 initial_state 递推，use_qk_l2norm_in_kernel 控制 Q/K 归一；返回的 final state 由 output_final_state 控制，存储精度是 FP32。 原采样验收。

原包 `linear_attention/gdn_prefill_bf16_state_fp32/problem/reference.py:35`，候选 `solution.py:31` → `_device_facts@65；initial_state.contiguous@49；torch.empty_like@55；torch.cuda.current_stream@78；output.unsqueeze@121；torch.empty@70；cu_seqlens.contiguous@72；tvm_ffi.use_torch_stream@79；chunk_gated_delta_rule_gdn_cp_sm100@102；_noncp@118；_copy_tensor@123；g.squeeze@47；beta.squeeze@48；cu_seqlens.numel@64；x.squeeze@46`。

<a id="kda-raw-prefill-state-bf16"></a> <a id="acceptance-kda-raw-prefill-state-bf16"></a> **`kda_raw_prefill_state_bf16`**。以未经前处理的 gate 开始，核 output 与原位更新的 initial_state；启用 checkpoint_every_n_tokens 时还应验每次保存的位置和数值。 原采样验收。

原包 `linear_attention/kda_raw_prefill_state_bf16/problem/reference.py:44`，候选 `solution.py:28` → `_kda_plan@107；_kda_entry@179；torch.cuda.current_stream@98；torch.cuda.get_device_capability@56；torch.empty_like@83；output.is_contiguous@84；torch.empty@87；cu_seqlens.numel@97；torch.cuda.get_device_properties@100；tvm_ffi.use_torch_stream@125；t.is_contiguous@59；state_checkpoints.is_contiguous@79；checkpoint_cu_starts.is_contiguous@80；beta.is_contiguous@85；beta.data_ptr@85`。

[按编程问题回目录](../../README.md#by-problem)
