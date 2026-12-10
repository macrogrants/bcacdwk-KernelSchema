# PORTABLE · 输入与测试条件（26）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-244496ae35997"></a> 入口要求 `dv.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L1087)

<a id="rule-39f636bd50e49"></a> 入口要求 `dv.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L1090)

<a id="rule-9e2c4b2c28191"></a> 入口要求 `dv.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L1089)

<a id="rule-5ce19268d18f6"></a> 入口要求 `dv.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L1092)

<a id="rule-39973c81731ba"></a> 入口要求 `!paged_KV &#124;&#124; page_block_size % 256 == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L583)

<a id="rule-ed75002d913cd"></a> 入口要求 `!paged_KV &#124;&#124; page_block_size % 256 == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L584)

<a id="rule-b0169bb01e8f8"></a> 入口要求 `cu_seqlens_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L550)

<a id="rule-c5cec742a68c8"></a> 入口要求 `cu_seqlens_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L551)

<a id="rule-415dc95deeb8e"></a> 入口要求 `cu_seqlens_q.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L549)

<a id="rule-9a651aac80223"></a> 入口要求 `cu_seqlens_q.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L550)

<a id="rule-25f5e62dfdfdd"></a> 入口要求 `is_sm8x_min` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L542)

<a id="rule-58d966d063ce8"></a> 入口要求 `is_sm8x_min` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L543)

<a id="rule-2212656c73b4c"></a> 入口要求 `k.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L547)

<a id="rule-5eab387fbc0f4"></a> 入口要求 `k.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L548)

<a id="rule-dbd7a17e462b7"></a> 入口要求 `k.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L566)

<a id="rule-f1093123dc7bb"></a> 入口要求 `k.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L567)

<a id="rule-6ddd3eabb09b3"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L565)

<a id="rule-2881568a1216b"></a> 入口要求 `q.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L566)

<a id="rule-70866c06f0550"></a> 入口要求 `q_dtype == torch::kFloat16 &#124;&#124; q_dtype == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L545)

<a id="rule-2b9914fc37443"></a> 入口要求 `q_dtype == torch::kFloat16 &#124;&#124; q_dtype == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L546)

<a id="rule-45f04b5466655"></a> 入口要求 `v.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L548)

<a id="rule-57cf64468b4cc"></a> 入口要求 `v.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L549)

<a id="rule-5d45b0233e3d3"></a> 入口要求 `v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L567)

<a id="rule-2fcd097cb3a9c"></a> 入口要求 `v.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L568)

<a id="rule-347a09069a944"></a> 入口要求 `leftpad_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L711)

<a id="rule-a983cd5a89d49"></a> 入口要求 `leftpad_k.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L714)

<a id="rule-69a31a3fc7994"></a> 入口要求 `out.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L635)

<a id="rule-f063fe903dc4f"></a> 入口要求 `out.dtype() == q_dtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L636)

<a id="rule-cdf04c71655c2"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L637)

<a id="rule-f1f3b34e477d9"></a> 入口要求 `out.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L638)

<a id="rule-d58edbebbc776"></a> 入口要求 `block_table.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L561)

<a id="rule-4d30ed5c36a04"></a> 入口要求 `block_table.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L562)

<a id="rule-60d6dbb6ad7f7"></a> 入口要求 `block_table.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L562)

<a id="rule-8dadf432aa037"></a> 入口要求 `block_table.stride(-1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L563)

<a id="rule-ed2dcffabd7e7"></a> 入口要求 `seqused_k_.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L626)

<a id="rule-31f65dfcc93dd"></a> 入口要求 `seqused_k_.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L627)

<a id="rule-40d796708795f"></a> 入口要求 `seqused_k_.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/flash_api.cpp#L627)

<a id="rule-94aebcd254061"></a> 入口要求 `seqused_k_.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/flash_api.cpp#L628)

<a id="rule-1b88357ba1940"></a> 入口要求 `topk_pos.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L79)

<a id="rule-d056df7338116"></a> 入口要求 `topk_pos.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L82)

<a id="rule-70ae263ef80fd"></a> 入口要求 `topk_pos.size(0) == topk_scale.size(0)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L84)

<a id="rule-76901a3be05ce"></a> 入口要求 `topk_pos.size(1) == topk_scale.size(1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L86)

<a id="rule-05257dcb9bbc3"></a> 入口要求 `topk_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L80)

<a id="rule-cbbf5b0f7963e"></a> 入口要求 `topk_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L83)

<a id="rule-ef0f17b7c55eb"></a> 入口要求 `x.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L78)

<a id="rule-fa59484da83e4"></a> 入口要求 `x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L81)

<a id="rule-660780c500836"></a> 入口要求 `shared_output_tensor.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L92)

<a id="rule-ff198e7f546b8"></a> 入口要求 `shared_output_tensor.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L94)

<a id="rule-bc3f25286b4c5"></a> 入口要求 `shared_output_tensor.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L93)

<a id="rule-e4a94ddfbe5ac"></a> 入口要求 `cu_seqlens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L177)

<a id="rule-1ddeafb17097a"></a> 入口要求 `cu_seqlens.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L180)

<a id="rule-0f2b50e0fdc71"></a> 入口要求 `num_seq_pad_per_group % tilem == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L201)

<a id="rule-29afde9e5b541"></a> 入口要求 `seqlens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L176)

<a id="rule-a3714f25be39c"></a> 入口要求 `seqlens.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L179)

<a id="rule-fce26027aefd4"></a> 入口要求 `x_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L175)

<a id="rule-9ae90a7df2519"></a> 入口要求 `x_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L178)

<a id="rule-d4e339f8b4637"></a> 入口要求 `cos_sin.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L25)

<a id="rule-db0e277cd5f00"></a> 入口要求 `kvcache_indices.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L27)

<a id="rule-99b236d0d6a22"></a> 入口要求 `num_seqlen_per_req.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L26)

<a id="rule-bc715ccc75746"></a> 入口要求 `qkv.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L24)

<a id="rule-81383ab8eb2e9"></a> 入口要求 `k_norm_weight_opt.value().scalar_type() == torch::kFloat` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L76)

<a id="rule-100c70f4ede38"></a> 入口要求 `out_k_opt.value().is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L58)

<a id="rule-2c27e84b7bc39"></a> 入口要求 `out_q.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L50)

<a id="rule-09270f5e28fa8"></a> 入口要求 `out_v.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L65)

<a id="rule-041a014a1a78a"></a> 入口要求 `q_norm_weight_opt.value().scalar_type() == torch::kFloat` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L72)

<a id="rule-ffeb8f49495a9"></a> 入口要求 `cos_sin.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L106)

<a id="rule-12f5cee8a3206"></a> 入口要求 `k_scale.dim() == 1 && k_scale.size(0) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L109)

<a id="rule-c9fa836021d9f"></a> 入口要求 `kcache.dtype().itemsize() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L113)

<a id="rule-277e4445aec73"></a> 入口要求 `kvcache_indices.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L108)

<a id="rule-d0572bd29cfac"></a> 入口要求 `num_seqlen_per_req.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L107)

<a id="rule-d3c4f3e733b6e"></a> 入口要求 `qkv.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L105)

<a id="rule-44d8b8337e572"></a> 入口要求 `qkv.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L112)

<a id="rule-ce3d5c81e0c21"></a> 入口要求 `quant_policy == 1 &#124;&#124; quant_policy == 2` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L111)

<a id="rule-136b179d3e525"></a> 入口要求 `v_scale.dim() == 1 && v_scale.size(0) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L110)

<a id="rule-6c11903fd6e9c"></a> 入口要求 `vcache.dtype().itemsize() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L114)

<a id="rule-fb3607589607b"></a> 入口要求 `k_norm_weight_opt.value().scalar_type() == torch::kFloat` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L192)

<a id="rule-1d3b4bac1f1bd"></a> 入口要求 `out_k.is_contiguous() && out_k.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L176)

<a id="rule-5054e8a0371e0"></a> 入口要求 `out_q.is_contiguous() && out_q.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L145)

<a id="rule-83e7661aeba73"></a> 入口要求 `out_v.is_contiguous() && out_v.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L181)

<a id="rule-72a9a8d8fa400"></a> 入口要求 `q_norm_weight_opt.value().scalar_type() == torch::kFloat` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L188)

<a id="rule-fa61b32a4a26b"></a> 入口要求 `q_scale_inv_opt.has_value()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L198)

<a id="rule-8dab2f7d46119"></a> 入口要求 `q_scale_inv_opt.value().scalar_type() == torch::kFloat` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/rope/entry.cc#L199)

<a id="rule-233a735d235b2"></a> 测试要求 `float(destination_ref.at({0, i})) == float(source_ref.at({0, i}))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L89)

<a id="rule-8065ffae34b19"></a> 测试要求 `float(destination_ref.at({0, i})) == float(source_ref.at({0, i}))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L89)

<a id="rule-e5dbe4dc7b4fa"></a> 测试要求 `static_cast<int>(src[k]) == static_cast<int>(dst[k])` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion_subbyte.cu#L56)

<a id="rule-a0006c201e24d"></a> 测试要求 `static_cast<int>(src[k]) == static_cast<int>(dst[k])` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion_subbyte.cu#L56)

<a id="rule-3e2cc5a84cd27"></a> 测试要求 `float(destination.host_view().at({0, i})) == float(source.host_view().at({0, i}))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L85)

<a id="rule-da751ecfc0b1c"></a> 测试要求 `float(destination.host_view().at({0, i})) == float(source.host_view().at({0, i}))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L85)

<a id="rule-407b5c0db2ee0"></a> 测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L148)

<a id="rule-221fdac4b60a1"></a> 测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L148)

<a id="rule-37ab241c21678"></a> 入口要求 `input.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L163)

<a id="rule-4585e0fb4935d"></a> 入口要求 `input.scalar_type() == torch::kFloat32 &#124;&#124; input.scalar_type() == torch::kFloat16 &#124;&#124; input.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L166)

<a id="rule-50b36f4e923c8"></a> 入口要求 `output_tensor.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L172)

<a id="rule-8e8c975084285"></a> 入口要求 `output_tensor.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L173)

<a id="rule-1283572d40313"></a> 入口要求 `output_tensor.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L175)

<a id="rule-ca723e3e829c3"></a> 入口要求 `output_tensor.sizes() == input.sizes()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L174)

<a id="rule-78bf6e7fe55e5"></a> 入口要求 `scale.has_value()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L178)

<a id="rule-4fbbb3898086f"></a> 入口要求 `scale_tensor.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L180)

<a id="rule-dc29018ba6754"></a> 入口要求 `scale_tensor.numel() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L182)

<a id="rule-606bb7b71d273"></a> 入口要求 `scale_tensor.scalar_type() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/activation/entry.cc#L181)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
