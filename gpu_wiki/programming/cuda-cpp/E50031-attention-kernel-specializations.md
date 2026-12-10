# E50031　attention 形状、类型和编译特化

FlashAttention 的 head dimension、forward/backward、输入 dtype、causal/local、split、paged 与目标特化共同决定可发射函数。编译时关闭某个 HDIM 族后，即使运行时形状合法也没有该实例。QK 和 V 的 head_dim 可以不同，要核两项模板维度。

适用条件为 CUDA C++，具名 FlashAttention/FlashInfer 版本与精度；已编译、注册和执行分列。

<a id="contract"></a>

## 输入和验证

SM90 backward 的 128/128 无 mask 选择 M80×N128；causal、local 或 sparse Q=128 改为 M64，sparse Q=160 可保留 M80。head_dim 192 时 V=128/192 的 dO stage 分别为 2/1。确认实际编译目标和函数后再归因性能。

<a id="instantiations"></a>

## 可编译的形状与宏组合

FlashAttention 6f644f9e 的 Hopper 前向先由 `ARCH_SWITCH` 映射架构。默认 86/89 映至 86，其余低于 90 映至 80，其余取 90。禁用 SM8x 时固定 90。Split 来自 num_splits>1，PagedKVNonTMA 来自 page_table 存在且 !pagedkv_tma，Has_softcap 来自 softcap>0。禁用对应特性的宏会把开关固定为假。最终 PackGQA = PackGQA_ || Arch<90 || PagedKVNonTMA || Split。外层 constexpr 的最后两项为 PackGQA、Has_softcap，内层 run_mha_fwd_ 依次为 Has_softcap、PackGQA。

矩阵的 first_enabled_ge(d) 表示沿编译时保留的 HDIM64、96、128、192、256 顺序取第一个不小于 d 的值。较小分支已 return 后不再往下试。只对已通过上游调用参数检查的输入使用分支表。若 QK 选 64、Arch=90、差维特化启用且为 FP16/BF16，V≤64 选 64，64<V≤256 选 256，V>256 选 512。FP8 的 64 分支固定 V 特化 64。QK 选 192 且 Arch=90 时，差维开关启用且 V≤128 才选 192/128。

合并核先试 `is_fp32`，再试 `is_bf16`，其余走 `half`；每种 dtype 按 `dv ≤ 64` 选 64、`dv > 64` 选 128（例如 `is_fp32` 与 `is_bf16` 均为假且 `dv = 96` 时发射 `run_mha_fwd_combine_<cutlass::half_t,float,128>`）。反向按 `is_bf16` 与 `d_rounded` 精确匹配（如 BF16、`d_rounded = 128` 进入 BF16 的 128 特化）。传统 `csrc/flash_attn` 前向只有在 `num_splits ≤ 1` 且 `force_split_kernel = false` 时才走普通核，一旦强制开关为真即改走 split-KV。

[逐分支、逐翻译单元的模板实参](E50031-flashattention-specializations.tsv) 区分特化定义、显式实例化、特化内部调用和控制流。局部预处理守卫描述源文件，实际构建还要由 hopper/setup.py 选择该 dtype、目标和功能的翻译单元。源码中的实例不能证明某个 wheel 已链接它，实际 launch 还须运行时命中。该修订按 PyTorch 版本分源，2.9.0.dev20250830 起选择 flash_api_stable.cpp；上述前向、combine 与反向条件顺序在两个源文件一致。另列两条 FlashInfer 0cb2bc9b 的 SM120 NVFP4 派发，其 d 必须等于 64 或 128，OType 由 out.dtype 选择。

## 相关条目

[attention 后端选择和 split-KV 合并](E50008-attention-backends-and-split-kv.md) · [DSL attention 的前后向与 split-KV](../cute-dsl/E70008-paged-attention-forward-and-backward.md)
