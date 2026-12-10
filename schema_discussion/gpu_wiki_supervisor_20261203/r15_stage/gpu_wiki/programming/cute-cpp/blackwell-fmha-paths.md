# Blackwell FMHA · 选 context、生成或反向路径

先决定本次 query 的角色、KV 页大小与 head dimension，再决定搬运方式。以下是 CUTLASS 的例 77；历史 L20D 的 task 名与这一独立示例的 ABI 和输入不能互相代替。

<a id="forward"></a>

## Context 与 generation 的 tile

Context 把 M 当作 query 序列维，取 M=256、N=128，靠 TMA 载入。generation 将 M 改作 query 分组维，tile M=128，实际组数最多 32，N（KV 长度块）可取 64/128/256，改用 cp.async 以适配不规则读取。总体前向介绍列 head_dim 32、64、128 及 FP8/FP16/BF16；4.1.0 勘误单独限定 fmha_gen 的 head_dim=128。给 head_dim=64 的 context 与同宽 generation 应先查不同入口。每 CTA 分得两个 tile，在矩阵乘与 softmax 阶段交替工作。 [定版文档第 3–18 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/README.md#L3-L18) [定版文档第 64–72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/README.md#L64-L72)

<a id="varlen"></a>

## 可变长度与融合时验哪一块内存

这版要求首个输出 batch 前留一块有效但未消费的 padding；输入 tensor 不需同样 padding，但须排除 NaN/Inf，并按 problem_shape 设置 total_length。只测试全满序列会错过这个输出边界。若分数变换只依赖逻辑坐标和第一次 GEMM 的 accumulator，可从 apply_mask 进入。变换若需要额外读取 global 数据，则要修改 mainloop collective 并安排加载与完成。 [定版文档第 9–23 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/README.md#L9-L23) [定版文档第 66–72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/README.md#L66-L72)

<a id="backward"></a>

## 反向为什么不能只计一个 kernel

常规反向列 head_dim 64/128、FP8/FP16/BF16，query/KV 序列分块皆为 128，以 TMA 读入并支持 causal mask。分开辨认预先从 O/dO 得到行归约的 FmhaKernelBwdSumOdO、主 Sm100FmhaBwdKernelTmaWarpSpecialized、最后将 FP32 dQ 转成目标精度的 FmhaKernelBwdConvert。要计完整反向，对同一请求求三段相应时间。MLA 反向的例子另外显式给 d=192、d_vo=128。 [定版文档第 25–44 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/README.md#L25-L44)

<a id="mla"></a>

## 64-token 页和 128-token 页可用同一 MLA 数据路径吗

权重吸收的推理例使用 latent 维 512、RoPE 维 64 和双 SM 矩阵运算。无分页或页大小 128 时可考虑 TMA；cp.async 路径允许不超过 128 的 2 的幂页大小。因此 64 可走后一条，96 不满足该页大小合同。支持 FP16/BF16/FP8 输入输出，分页时可变长度。旧描述同时提到免 softmax 的 B2B 基准，4.1.0 变更说明已关闭该模式；4.4.0 的变更列 SM103 支持。这些是例程的版本说明，当前请求仍须实际验输出。 [定版文档第 46–72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/README.md#L46-L72)

[返回Blackwell FMHA 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)
