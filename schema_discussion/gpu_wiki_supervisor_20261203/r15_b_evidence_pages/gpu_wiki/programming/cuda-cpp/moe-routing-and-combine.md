# MoE 路由、专家计算与结果合并



<a id="bf16-fused-moe"></a>

## bf16_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 146 行；_call→self.native.bf16_mega_moe@144。参考位置 reference.py:80。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-bf16-fused-moe"></a>

**输入和输出控制。** 让两个 expert 都路由到同一个 token，并令两个路径的权重不同。分别算完第一次投影、激活、第二次投影后乘各自路由分数再求和。另给一个 expert 零 token，可检出把 index_add 累加写成覆盖以及空段越界。

此题参考 原位写缓冲区，返回 None。传参顺序为 `y, l1_weights, l2_weights, shared_l1_weights, shared_l2_weights, cumulative_local_expert_recv_stats, sym_buffer, sym_buffer_ptrs, rank_idx, num_max_tokens_per_rank, num_experts, num_topk, activation, activation_clamp_opt, fast_math, activation_alpha, activation_beta`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/moe/bf16_fused_moe`，参考 `reference.py` 第 80–85 行，SHA-256 `c411469b89fd71d6dc13a63f77cfb3f21571dd2663f3ab2de525376360cf2698`。

候选正常入口 `candidate/solution.py`:146，连接到 `_call→self.native.bf16_mega_moe@144`。构建入口 `solution.py:18`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fp8-mxfp4-fused-moe"></a>

## fp8_mxfp4_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 149 行；_call→self.native.fp8_fp4_mega_moe@147。参考位置 reference.py:153。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-fp8-mxfp4-fused-moe"></a>

**输入和输出控制。** 让两个 expert 都路由到同一个 token，并令两个路径的权重不同。分别算完第一次投影、激活、第二次投影后乘各自路由分数再求和。另给一个 expert 零 token，可检出把 index_add 累加写成覆盖以及空段越界。

此题参考 原位写缓冲区，返回 None。传参顺序为 `y, l1_weights, l2_weights, shared_l1_weights, shared_l2_weights, cumulative_local_expert_recv_stats, sym_buffer, sym_buffer_ptrs, rank_idx, num_max_tokens_per_rank, num_experts, num_topk, recipe, activation, activation_clamp_opt, fast_math, activation_alpha, activation_beta`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/moe/fp8_mxfp4_fused_moe`，参考 `reference.py` 第 153–158 行，SHA-256 `973f488967c492c8ad1b93539e5effc622caff8500d8136449e27ddac8dd11eb`。

候选正常入口 `candidate/solution.py`:149，连接到 `_call→self.native.fp8_fp4_mega_moe@147`。构建入口 `solution.py:18`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="fp8-scaled-fused-moe"></a>

## fp8_scaled_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 853 行；_build@905。参考位置 reference.py:52。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

<a id="acceptance-fp8-scaled-fused-moe"></a>

**输入和输出控制。** 让两个 expert 都路由到同一个 token，并令两个路径的权重不同。分别算完第一次投影、激活、第二次投影后乘各自路由分数再求和。另给一个 expert 零 token，可检出把 index_add 累加写成覆盖以及空段越界。

此题参考 返回 `output`。传参顺序为 `topk_ids, routing_bias, hidden_states, hidden_states_scale, gemm1_weights, gemm1_weights_scale, gemm2_weights, gemm2_weights_scale, num_experts, top_k, n_group, topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type, use_shuffled_weight, weight_layout, do_finalize, enable_pdl, gemm1_lora_delta, output, tune_max_num_tokens, fp8_quantization_type, activation_type, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, valid_hidden_size, valid_intermediate_size`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/moe/fp8_scaled_fused_moe`，参考 `reference.py` 第 52–57 行，SHA-256 `0c37dee56b760edb3aed7c267c084c57310758bd95d50f4cdb714c24f1bc6bdd`。

候选正常入口 `candidate/solution.py`:853，连接到 `_build@905；lib.moe_launch@1000；_pick_cfg@951；_scratch@952；torch.cuda.is_current_stream_capturing@955；_FAST.get@870；ids.to@920；ids.is_contiguous@921；ids.contiguous@922；scores.to@924；scores.is_contiguous@925；scores.contiguous@926；hidden_states.is_contiguous@927；hidden_states.contiguous@928；hidden_states_scale.is_contiguous@932`。构建入口 `solution.py:48`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fp8-scaled-fused-moe)

<a id="mxfp8-fused-moe"></a>

## mxfp8_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 149 行；_call→self.native.fp8_fp4_mega_moe@147。参考位置 reference.py:143。内部合同自述，原有权读者按「按原包 sampled 条件核验」回读原件。

<a id="acceptance-mxfp8-fused-moe"></a>

**输入和输出控制。** 让两个 expert 都路由到同一个 token，并令两个路径的权重不同。分别算完第一次投影、激活、第二次投影后乘各自路由分数再求和。另给一个 expert 零 token，可检出把 index_add 累加写成覆盖以及空段越界。

此题参考 原位写缓冲区，返回 None。传参顺序为 `y, l1_weights, l2_weights, shared_l1_weights, shared_l2_weights, cumulative_local_expert_recv_stats, sym_buffer, sym_buffer_ptrs, rank_idx, num_max_tokens_per_rank, num_experts, num_topk, recipe, activation, activation_clamp_opt, fast_math, activation_alpha, activation_beta`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/moe/mxfp8_fused_moe`，参考 `reference.py` 第 143–148 行，SHA-256 `eaf7a25a1518594d68252faae8cdce027b6cae21a9bf1f7e2bc27a7b5698f5f0`。

候选正常入口 `candidate/solution.py`:149，连接到 `_call→self.native.fp8_fp4_mega_moe@147`。构建入口 `solution.py:18`。验收为 passed_sampled。这个入口的执行证据限于该批原验收。

<a id="nvfp4-fused-moe"></a>

## nvfp4_fused_moe

给每个 expert 选路由行并用该组投影、activation 和第二次投影处理。按权重用 index_add_ 合并回原 token，比较最后 dtype。 调用定位到 solution.py 第 1023 行；self._fast.get@1101。参考位置 reference.py:96。内部合同自述，原有权读者按「同树认证并有本批 NCU 窗口」回读原件。

同一算子可按该题原 case CSV 回查同树计时。[其余算子怎样判断有没有测窗](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#other-operators)

[返回 GPU Wiki 目录](../../README.md#by-problem)

<a id="acceptance-nvfp4-fused-moe"></a>

**输入和输出控制。** 让两个 expert 都路由到同一个 token，并令两个路径的权重不同。分别算完第一次投影、激活、第二次投影后乘各自路由分数再求和。另给一个 expert 零 token，可检出把 index_add 累加写成覆盖以及空段越界。

此题参考 返回 `[output]`。传参顺序为 `topk_ids, routing_bias, hidden_states, hidden_states_scale, gemm1_weights, gemm1_weights_scale, gemm1_bias, gemm1_alpha, gemm1_beta, gemm1_clamp_limit, gemm2_weights, gemm2_weights_scale, gemm2_bias, output1_scale_scalar, output1_scale_gate_scalar, output2_scale_scalar, num_experts, top_k, n_group, topk_group, intermediate_size, local_expert_offset, local_num_experts, routed_scaling_factor, routing_method_type, do_finalize, enable_pdl, activation_type, per_token_scale, output, tune_max_num_tokens, gemm1_lora_delta, valid_hidden_size, valid_intermediate_size, num_fused_shared_experts, hidden_states_scale_layout`。固定原包 `kernel_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe`，参考 `reference.py` 第 96–101 行，SHA-256 `4fccbab4f84e063d70fc019d4ba77a63f3464b41fd5c5965aa2eb586e8289833`。

候选正常入口 `candidate/solution.py`:1023，连接到 `self._fast.get@1101；self._workspace@1507；lib.moe_run@1560；self._fast.clear@1565；lib.moe_zero_probe@1485；_lib@1110；_c@1142；self.ensure_tables@1166；_pick_cfg@1169；os.environ.get@1415；_env_get@1447；_ptr@1533；_ABI@1554；_raw_stream@1104；mrun@1106`。构建入口 `nvfp4_moe.cu:9823`。验收为 certified。采集 2025.4.1.0 的同树历史窗可按 case 核对。[本题每窗 launch 与 CSV 行](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#nvfp4-fused-moe)
