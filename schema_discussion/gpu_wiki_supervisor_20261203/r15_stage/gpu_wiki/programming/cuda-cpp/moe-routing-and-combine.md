# MoE · 如何验证多个 expert 的回写

令两个 expert 选中同一个 token，给两条路设置不同路由分数。分别计算第一投影、激活和第二投影，按权重求和；另设一个空 expert。这个小例区分累加与覆盖，也会暴露把别组权重/scale 用错的问题。

**受众和回源。** 这是原算子包用户可用的合同摘要，人工输入可自行构造。下文参考位置相对 `kernel_wiki/aka-cuda-operators-20261030/operators/`，固定树 `448ab852500e244b07dff024418c27e6d097f320`。原输入、原始时长和部署字段仍在原权限位置。

<a id="bf16-fused-moe"></a> <a id="acceptance-bf16-fused-moe"></a> **`bf16_fused_moe`**。两次 expert 投影各自在参考规定的位置转换成 BF16 后再参与下一步；按路由分数将同一 token 的专家输出累积回 y。 原位写指定输出，返回 None。 原采样验收。

原包 `moe/bf16_fused_moe/problem/reference.py:80`，候选 `solution.py:146` → `_call→self.native.bf16_mega_moe@144`。

<a id="fp8-mxfp4-fused-moe"></a> <a id="acceptance-fp8-mxfp4-fused-moe"></a> **`fp8_mxfp4_fused_moe`**。FP8 激活与 packed MXFP4 expert 权重分别解码，送入两次不同方向的投影；核每个 expert 的 scale 与路由分配相符。 原位写指定输出，返回 None。 原采样验收。

原包 `moe/fp8_mxfp4_fused_moe/problem/reference.py:153`，候选 `solution.py:149` → `_call→self.native.fp8_fp4_mega_moe@147`。

<a id="fp8-scaled-fused-moe"></a> <a id="acceptance-fp8-scaled-fused-moe"></a> **`fp8_scaled_fused_moe`**。hidden-state scale 经转置后按 128 展开，两个 expert 权重的 scale 各沿两维按 128 展开。第二次投影按 score 累积，最后写回 output。 返回输出 tensor。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#fp8-scaled-fused-moe)

原包 `moe/fp8_scaled_fused_moe/problem/reference.py:52`，候选 `solution.py:853` → `_build@905；lib.moe_launch@1000；_pick_cfg@951；_scratch@952；torch.cuda.is_current_stream_capturing@955；_FAST.get@870；ids.to@920；ids.is_contiguous@921；ids.contiguous@922；scores.to@924；scores.is_contiguous@925；scores.contiguous@926；hidden_states.is_contiguous@927；hidden_states.contiguous@928；hidden_states_scale.is_contiguous@932`。

<a id="mxfp8-fused-moe"></a> <a id="acceptance-mxfp8-fused-moe"></a> **`mxfp8_fused_moe`**。MXFP8 的 scale 由编码恢复。参考要求 E8M0 字节小于 255；NaN scale 在本输入域之外。逐 expert 检查 scale 在行/K 两轴的扩展。 原位写指定输出，返回 None。 原采样验收。

原包 `moe/mxfp8_fused_moe/problem/reference.py:143`，候选 `solution.py:149` → `_call→self.native.fp8_fp4_mega_moe@147`。

<a id="nvfp4-fused-moe"></a> <a id="acceptance-nvfp4-fused-moe"></a> **`nvfp4_fused_moe`**。NVFP4 权重的 scale、可选每 token scale 和输出 scale 分属不同步骤；输出缓冲按原入口交还为单元素列表。将它当成普通裸 tensor 会使调用者的返回 ABI 变化。 返回单元素列表。 同树认证；有同树五窗计数。[窗口结构](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/l20d-capture-accounting.md#nvfp4-fused-moe)

原包 `moe/nvfp4_fused_moe/problem/reference.py:96`，候选 `solution.py:1023` → `self._fast.get@1101；self._workspace@1507；lib.moe_run@1560；self._fast.clear@1565；lib.moe_zero_probe@1485；_lib@1110；_c@1142；self.ensure_tables@1166；_pick_cfg@1169；os.environ.get@1415；_env_get@1447；_ptr@1533；_ABI@1554；_raw_stream@1104；mrun@1106`。

[按编程问题回目录](../../README.md#by-problem)
