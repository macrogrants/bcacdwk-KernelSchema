# PORTABLE · 输入与测试条件（22）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-49222134a8b9e"></a> 入口要求 `colscale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L173)

<a id="rule-98387fc064b7e"></a> 入口要求 `colscale.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L172)

<a id="rule-f32a0f285677c"></a> 入口要求 `colscale.sizes() == c10::IntArrayRef{cols}` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L174)

<a id="rule-1d694368766a3"></a> 入口要求 `residual.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L157)

<a id="rule-9f3b52e946707"></a> 入口要求 `rowscale.dtype() == itype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L167)

<a id="rule-a1ac1744b2d94"></a> 入口要求 `rowscale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L165)

<a id="rule-0048f50834d80"></a> 入口要求 `rowscale.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L164)

<a id="rule-c26286b565989"></a> 入口要求 `rowscale.sizes() == c10::IntArrayRef{rows}` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L166)

<a id="rule-662556fa5cf56"></a> 入口要求 `x0_subset.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L183)

<a id="rule-6e1776627e235"></a> 入口要求 `x0_subset.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L180)

<a id="rule-cd9697c0bead0"></a> 入口要求 `z_subset.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L190)

<a id="rule-20e18185cb4a5"></a> 入口要求 `z_subset.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L187)

<a id="rule-a62d62d1e55c2"></a> 入口要求 `dz0.dtype() == otype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L675)

<a id="rule-93bd7bb269d15"></a> 入口要求 `dz0.dtype() == otype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L676)

<a id="rule-cc42671800185"></a> 入口要求 `dz0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L681)

<a id="rule-b4857465914a3"></a> 入口要求 `gamma0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L684)

<a id="rule-15947a9167b86"></a> 入口要求 `mu.dtype() == ctype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L677)

<a id="rule-ac36553ce7c9c"></a> 入口要求 `mu.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L682)

<a id="rule-8f26cf293c581"></a> 入口要求 `rsigma.dtype() == ctype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L678)

<a id="rule-7a2e8b0b033de"></a> 入口要求 `rsigma.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L683)

<a id="rule-e5e51c85b6dac"></a> 入口要求 `x.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L680)

<a id="rule-e97259f9017df"></a> 入口要求 `dmask0.dtype() == mtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L723)

<a id="rule-aef209e65e00a"></a> 入口要求 `dmask0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L724)

<a id="rule-b3438717fe05f"></a> 入口要求 `dmask1.dtype() == mtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L731)

<a id="rule-41eefe65b1e11"></a> 入口要求 `dmask1.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L732)

<a id="rule-1d79f0e8af787"></a> 入口要求 `dx.dtype() == rtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L715)

<a id="rule-5632560e4d4bd"></a> 入口要求 `dx.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L716)

<a id="rule-c41e7c8ff8da4"></a> 入口要求 `dz1.dtype() == otype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L700)

<a id="rule-d90729f923da3"></a> 入口要求 `dz1.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L701)

<a id="rule-14f4611d77099"></a> 入口要求 `gamma1.dtype() == wtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L707)

<a id="rule-25c6c37a5ff66"></a> 入口要求 `gamma1.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L709)

<a id="rule-6f953a662c09c"></a> 入口要求 `gamma1.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L708)

<a id="rule-897ed1d366245"></a> 入口要求 `gamma1.sizes() == gamma0.sizes()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L710)

<a id="rule-1788a3ab31726"></a> 入口要求 `gamma1_.has_value()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L705)

<a id="rule-e4de4725fc4e8"></a> 入口要求 `gamma0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L506)

<a id="rule-48662ee4e44f0"></a> 入口要求 `x0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L505)

<a id="rule-e3a2b53dd9474"></a> 入口要求 `beta0.dtype() == wtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L533)

<a id="rule-d41358314c4b1"></a> 入口要求 `beta0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L534)

<a id="rule-42450421bcff6"></a> 入口要求 `beta0.sizes() == gamma0.sizes()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L536)

<a id="rule-7377da1e83fd5"></a> 入口要求 `beta1.dtype() == wtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L549)

<a id="rule-3be8cb6c4c627"></a> 入口要求 `beta1.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L550)

<a id="rule-8fe71dee055e5"></a> 入口要求 `beta1.sizes() == gamma0.sizes()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L552)

<a id="rule-c86b5b2d8312a"></a> 入口要求 `gamma1.dtype() == wtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L541)

<a id="rule-e68101ccc33a5"></a> 入口要求 `gamma1.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L543)

<a id="rule-d833a68782896"></a> 入口要求 `gamma1.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L542)

<a id="rule-66d28d4193d2f"></a> 入口要求 `gamma1.sizes() == gamma0.sizes()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L544)

<a id="rule-7b0d44676e432"></a> 入口要求 `residual.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L526)

<a id="rule-4bb33c896eaa3"></a> 入口要求 `x1.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L519)

<a id="rule-f64cc2a731ebc"></a> `::epilogue_predication`。测试失败的条件是该谓词不成立：`CUTE_STL_NAMESPACE::is_same_v<ComputeTypeC, typename TRC::value_type>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L71)

<a id="rule-f1f6dbdc3f4d7"></a> `::epilogue_predication`。测试失败的条件是该谓词不成立：`CUTE_STL_NAMESPACE::is_same_v<ComputeTypeC, typename TRC::value_type>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L71)

<a id="rule-a9fc229ac66ee"></a> `::epilogue_predication`。测试失败的条件是该谓词不成立：`CUTE_STL_NAMESPACE::is_same_v<ComputeTypeC, typename TRC::value_type>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L71)

<a id="rule-57f526f94612c"></a> 入口要求 `in_residual.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L28)

<a id="rule-1da89bedfd25f"></a> 入口要求 `in_residual.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L38)

<a id="rule-13f377e1da6f4"></a> 入口要求 `input.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L26)

<a id="rule-940588fd528f6"></a> 入口要求 `input.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L35)

<a id="rule-f789c02e5e4af"></a> 入口要求 `mc_input.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L27)

<a id="rule-4e245eca6cbfe"></a> 入口要求 `mc_input.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L36)

<a id="rule-b0e960fee1ac7"></a> 入口要求 `mc_output.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L30)

<a id="rule-3016e0a2ca211"></a> 入口要求 `mc_output.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L41)

<a id="rule-c94ae8fc9e7f9"></a> 入口要求 `out_residual.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L31)

<a id="rule-860615fbfedc9"></a> 入口要求 `out_residual.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L43)

<a id="rule-774ef55d01e7e"></a> 入口要求 `output.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L29)

<a id="rule-23e04044c302b"></a> 入口要求 `output.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L40)

<a id="rule-8c1ebab178a5f"></a> 入口要求 `signal.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L33)

<a id="rule-eae74bf7827a3"></a> 入口要求 `signal.scalar_type() == torch::kInt64` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L46)

<a id="rule-982df27c0fb6d"></a> 入口要求 `weight.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L32)

<a id="rule-6734438fc590b"></a> 入口要求 `weight.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L45)

<a id="rule-b5b6dbac2b7aa"></a> 入口要求 `buffer_flags.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L98)

<a id="rule-17eb9eb314a9d"></a> 入口要求 `buffer_flags.scalar_type() == torch::kUInt32 &#124;&#124; buffer_flags.scalar_type() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L119)

<a id="rule-bd30a8a528889"></a> 入口要求 `data_buffer_ptrs.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L96)

<a id="rule-b586c88bd992a"></a> 入口要求 `data_buffer_ptrs.scalar_type() == torch::kInt64` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L117)

<a id="rule-b999324d9ec4d"></a> 入口要求 `input_x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L94)

<a id="rule-472f793cc2aca"></a> 入口要求 `input_x.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L105)

<a id="rule-bc559f47827d6"></a> 入口要求 `multicast_x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L95)

<a id="rule-671603f9c7a2d"></a> 入口要求 `multicast_x.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L107)

<a id="rule-3d4a5f6e6ffbd"></a> 入口要求 `multinode_x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L97)

<a id="rule-a987ec36225c0"></a> 入口要求 `output_x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L99)

<a id="rule-edc7d41657a39"></a> 入口要求 `output_x.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L109)

<a id="rule-d6ce031567016"></a> 入口要求 `residual_in.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L100)

<a id="rule-ee8fcabdb324e"></a> 入口要求 `residual_in.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L111)

<a id="rule-924c49b6b84ad"></a> 入口要求 `residual_out.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L101)

<a id="rule-e0e5f04f3c060"></a> 入口要求 `residual_out.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L113)

<a id="rule-ccbfeae8161e5"></a> 入口要求 `status == cudaSuccess` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L189)

<a id="rule-d3e53fd6a28cb"></a> 入口要求 `weight_gamma.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L102)

<a id="rule-308db25f4af16"></a> 入口要求 `weight_gamma.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L115)

<a id="rule-a2e2be8080fb9"></a> 入口要求 `weight_gamma.dim() == 1 && weight_gamma.size(0) == token_dim` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/entry.cc#L145)

<a id="rule-b5d3564fc82bb"></a> 入口要求 `down_weight.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L466)

<a id="rule-d6d60098efd25"></a> 入口要求 `down_weight.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L476)

<a id="rule-6bb6e924ce851"></a> 入口要求 `down_weight_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L467)

<a id="rule-dd5aea2432df7"></a> 入口要求 `down_weight_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L477)

<a id="rule-f93674a0010ec"></a> 入口要求 `down_weight_scale.size(1) == down_weight.size(1) / 128` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L495)

<a id="rule-65491600a4f33"></a> 入口要求 `down_weight_scale.size(2) == (down_weight.size(2) / 128 + 3) / 4 * 4` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L497)

<a id="rule-227aa1a7de4d9"></a> 入口要求 `gate_up_weight.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L464)

<a id="rule-592361956a5fe"></a> 入口要求 `gate_up_weight.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L473)

<a id="rule-b6fe97c8fc884"></a> 入口要求 `gate_up_weight_scale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L465)

<a id="rule-1eb909bf2fa7a"></a> 入口要求 `gate_up_weight_scale.dtype() == torch::kFloat32 && down_weight_scale.dtype() == torch::kFloat32 && topk_scale.dtype() == torch::kFloat32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L458)

<a id="rule-9a4c6fc2cf744"></a> 入口要求 `gate_up_weight_scale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L474)

<a id="rule-c12453b5d6663"></a> 入口要求 `gate_up_weight_scale.size(1) == gate_up_weight.size(1) / 128` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L491)

<a id="rule-b79aa04288306"></a> 入口要求 `gate_up_weight_scale.size(2) == (gate_up_weight.size(2) / 128 + 3) / 4 * 4` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L493)

<a id="rule-06a74ea22035d"></a> 入口要求 `topk_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L468)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
