# PORTABLE · 输入与测试条件（23）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6858e03f33921"></a> 入口要求 `topk_ids.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L457)

<a id="rule-812eceee479c9"></a> 入口要求 `topk_ids.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L478)

<a id="rule-386d3b7175011"></a> 入口要求 `topk_ids.size(0) == topk_scale.size(0)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L482)

<a id="rule-3a8989c4818bb"></a> 入口要求 `topk_ids.size(1) == topk_scale.size(1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L484)

<a id="rule-ada81840b13c7"></a> 入口要求 `topk_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L469)

<a id="rule-ce044d19717ad"></a> 入口要求 `topk_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L479)

<a id="rule-d5267354253a5"></a> 入口要求 `x.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L462)

<a id="rule-406b2d405b4b5"></a> 入口要求 `x.dtype() == torch::kFloat8_e4m3fn && gate_up_weight.dtype() == torch::kFloat8_e4m3fn && down_weight.dtype() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L453)

<a id="rule-bbd28613573ff"></a> 入口要求 `x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L471)

<a id="rule-89b92e1b3e162"></a> 入口要求 `x_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L463)

<a id="rule-f7fe4f6e532f4"></a> 入口要求 `x_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L472)

<a id="rule-a7061c26fc1bb"></a> 入口要求 `x_scale.size(0) == x.size(0)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L489)

<a id="rule-391d1768d1b7f"></a> 入口要求 `x_scale.size(1) == x.size(1) / 128` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L490)

<a id="rule-7c02fa80a73bd"></a> 入口要求 `output.value().device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L555)

<a id="rule-77f2936f45676"></a> 入口要求 `output.value().dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L554)

<a id="rule-b5ab2b1685b38"></a> 入口要求 `shared_output_tensor.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L503)

<a id="rule-0ad4e9cffcd73"></a> 入口要求 `shared_output_tensor.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L505)

<a id="rule-4be49a3151bb0"></a> 入口要求 `shared_output_tensor.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L504)

<a id="rule-1e21c145e155f"></a> 入口要求 `down_weight.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L143)

<a id="rule-653116b197f7b"></a> 入口要求 `gate_up_scale.dtype() == torch::kFloat32 && down_scale.dtype() == torch::kFloat32 && act_and_mul_scale.dtype() == torch::kFloat32 && topk_scale.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L136)

<a id="rule-a1ba6c4bb6ac5"></a> 入口要求 `gate_up_weight.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L142)

<a id="rule-c80fbc3c23d4b"></a> 入口要求 `topk_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L144)

<a id="rule-f58e53239f3ba"></a> 入口要求 `topk_ids.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L135)

<a id="rule-e3beb8e281809"></a> 入口要求 `topk_ids.size(0) == topk_scale.size(0)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L154)

<a id="rule-e1e9b36cff579"></a> 入口要求 `topk_ids.size(1) == topk_scale.size(1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L156)

<a id="rule-bf47638670fc1"></a> 入口要求 `topk_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L145)

<a id="rule-d0086b8034037"></a> 入口要求 `topk_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L151)

<a id="rule-29885ae198bf1"></a> 入口要求 `x.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L141)

<a id="rule-1fd344718328b"></a> 入口要求 `x.dtype() == torch::kFloat8_e4m3fn && gate_up_weight.dtype() == torch::kFloat8_e4m3fn && down_weight.dtype() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L131)

<a id="rule-fe6bb2db1f5ce"></a> 入口要求 `output.value().device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L197)

<a id="rule-b81837655a6ef"></a> 入口要求 `output.value().dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L196)

<a id="rule-861d1f0a9883a"></a> 入口要求 `so.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L166)

<a id="rule-f6752ff0c564c"></a> 入口要求 `so.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L168)

<a id="rule-ffef9ff03430f"></a> 入口要求 `act_and_mul_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L292)

<a id="rule-aefbb0a1dd261"></a> 入口要求 `down_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L291)

<a id="rule-21fc42a3c8d06"></a> 入口要求 `down_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L300)

<a id="rule-cdf04f0ffcf08"></a> 入口要求 `down_weight.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L299)

<a id="rule-d927e62c553b5"></a> 入口要求 `gate_up_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L290)

<a id="rule-881e83c95bf0f"></a> 入口要求 `gate_up_scale.dtype() == torch::kFloat32 && down_scale.dtype() == torch::kFloat32 && act_and_mul_scale.dtype() == torch::kFloat32 && topk_scale.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L284)

<a id="rule-074a7c0ac0b8e"></a> 入口要求 `gate_up_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L298)

<a id="rule-16eceb36a358a"></a> 入口要求 `gate_up_weight.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L289)

<a id="rule-0a26abd6e25a8"></a> 入口要求 `gate_up_weight.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L297)

<a id="rule-0e116eaeae27a"></a> 入口要求 `topk_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L293)

<a id="rule-a0a00d89f3100"></a> 入口要求 `topk_ids.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L283)

<a id="rule-3b94cf51d9c10"></a> 入口要求 `topk_ids.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L301)

<a id="rule-72e76f42388c0"></a> 入口要求 `topk_ids.size(0) == topk_scale.size(0)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L305)

<a id="rule-2c852096e5db9"></a> 入口要求 `topk_ids.size(1) == topk_scale.size(1)` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L307)

<a id="rule-e2de4211523ef"></a> 入口要求 `topk_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L294)

<a id="rule-f36c3f2cc4460"></a> 入口要求 `topk_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L302)

<a id="rule-d3434797a1d1f"></a> 入口要求 `x.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L288)

<a id="rule-72fe598e16e2a"></a> 入口要求 `x.dtype() == torch::kFloat8_e4m3fn && gate_up_weight.dtype() == torch::kFloat8_e4m3fn && down_weight.dtype() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L279)

<a id="rule-e7a740f05f812"></a> 入口要求 `x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L296)

<a id="rule-d6f8a632cb13d"></a> 入口要求 `output.value().device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L348)

<a id="rule-156b5ade3c0ea"></a> 入口要求 `output.value().dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L347)

<a id="rule-717a28a7b968f"></a> 入口要求 `shared_output_tensor.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L316)

<a id="rule-e184020e64ddd"></a> 入口要求 `shared_output_tensor.dtype() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L318)

<a id="rule-ab0077688e1ac"></a> 入口要求 `shared_output_tensor.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L317)

<a id="rule-61f23cc16cc68"></a> 入口要求 `input.scalar_type() == torch::kBFloat16 && weight.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/entry.cc#L25)

<a id="rule-c4e4fb468bd40"></a> 入口要求 `running` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/normalization/entry.cc#L51)

<a id="rule-b5156986b9145"></a> 入口要求 `logits.dim() == 2` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L23)

<a id="rule-afb1f7c2de6ac"></a> 入口要求 `logits.scalar_type() == torch::kFloat32 &#124;&#124; logits.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L24)

<a id="rule-2fec3fd5af1f9"></a> 入口要求 `logits.stride(1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L29)

<a id="rule-a94429bb5ac46"></a> 入口要求 `logits_row_stride >= vocab_size` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L33)

<a id="rule-5788ad16d0cbe"></a> 入口要求 `t->dim() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L74)

<a id="rule-6bad8c5ecf3c5"></a> 入口要求 `t->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L72)

<a id="rule-18529f998e897"></a> 入口要求 `t->scalar_type() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L73)

<a id="rule-d7ef5711dc12f"></a> 入口要求 `gumbel_noise->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L128)

<a id="rule-9bc753d648efe"></a> 入口要求 `gumbel_noise->scalar_type() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L129)

<a id="rule-4071df38374ac"></a> 入口要求 `penalty_mask->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L49)

<a id="rule-cbea82cd2c5ea"></a> 入口要求 `penalty_mask->scalar_type() == torch::kUInt8` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L50)

<a id="rule-e2e89e05b2d9f"></a> 入口要求 `slot_id->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L56)

<a id="rule-2c5f34511ef8c"></a> 入口要求 `slot_id->scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L57)

<a id="rule-00c21ca96a352"></a> 入口要求 `topk->dim() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L91)

<a id="rule-c68d58b8d0d8c"></a> 入口要求 `topk->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L90)

<a id="rule-766d6a96c7c99"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L99)

<a id="rule-8f79cd0a3c916"></a> 入口要求 `logits.dim() == 2` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L170)

<a id="rule-76eb3ab67dea4"></a> 入口要求 `logits.scalar_type() == torch::kFloat32 &#124;&#124; logits.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L171)

<a id="rule-a41815af8650c"></a> 入口要求 `logits.stride(1) == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L176)

<a id="rule-0b2241deced81"></a> 入口要求 `logits_row_stride >= vocab_size` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L180)

<a id="rule-33fa80d53b2fd"></a> 入口要求 `draft_token_ids->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L222)

<a id="rule-703e9e37cc67e"></a> 入口要求 `draft_token_ids->scalar_type() == torch::kInt64` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L223)

<a id="rule-55e5b88983122"></a> 入口要求 `gumbel_noise->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L209)

<a id="rule-60c803f2c60f6"></a> 入口要求 `gumbel_noise->scalar_type() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L210)

<a id="rule-85bf3b635c140"></a> 入口要求 `temperature->dim() == 1` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L188)

<a id="rule-b56b004f805f3"></a> 入口要求 `temperature->is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L186)

<a id="rule-e73bb82014b6e"></a> 入口要求 `temperature->scalar_type() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/entry.cc#L187)

<a id="rule-b91cb0caa8224"></a> 入口要求 `false` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L44)

<a id="rule-987e60821df2c"></a> 入口要求 `cu_seqlens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L100)

<a id="rule-5dca152d7ae0c"></a> 入口要求 `seqlens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L99)

<a id="rule-6f703ee82457f"></a> 入口要求 `seqlens.dtype() == torch::kInt32 && cu_seqlens.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L105)

<a id="rule-c59e08bdd034c"></a> 入口要求 `w_scale.size(2) % 4 == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L112)

<a id="rule-28de48755d47b"></a> 入口要求 `weight.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L98)

<a id="rule-6ba37ad7b4c67"></a> 入口要求 `weight.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L102)

<a id="rule-c810b4372f671"></a> 入口要求 `x.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L97)

<a id="rule-26139cd22f5af"></a> 入口要求 `x.dtype() == torch::kFloat8_e4m3fn && weight.dtype() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L103)

<a id="rule-0a11899517351"></a> 入口要求 `x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L101)

<a id="rule-7d288b4ebce13"></a> 入口要求 `x_scale.dtype() == torch::kFloat32 && w_scale.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L107)

<a id="rule-86e40c2fad973"></a> 入口要求 `cu_seqlens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L27)

<a id="rule-5108d72d0aca6"></a> 入口要求 `seqlens.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L26)

<a id="rule-75b9e2a770c16"></a> 入口要求 `seqlens.dtype() == torch::kInt32 && cu_seqlens.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/entry.cc#L30)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
