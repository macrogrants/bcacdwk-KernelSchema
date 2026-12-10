# GEMM 和注意力 · 先核 backend，再核 scale 与 cache ABI

实际库路径由输入编码、例程、工具和可用后端共同决定。下面三个例子使用各自独立的公开修订。

<a id="runtime"></a>

### 为什么在 CC 10.3 上，同一张支持表不能证明两个后端都能走专用 GEMM

固定 FlashInfer 0cb2bc9b 的 C++ CUTLASS runner 按 CC 进入 SM103 JIT，已列 M=128、N=128/192/256、K=768，配 FP16/BF16 两种输出，共六项。wrapper 从 packed FP4 宽度还原逻辑 K，分别核 N/K 的整除与输出/scale 形状。DSL 代码虽保留 SM103 tactic 枚举，但这个修订先把 Sm103Kernel 设为 None，而实际分支要求 sm_version==103 且 Sm103Kernel 非空；该专用列表因此不可达。两条源码事实都不证明用户的 wheel 实际选择了哪个 tactic。[C++ 后端选择](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1439-L1470) · [JIT 配置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/core.py#L134-L155) · [DSL 发行门禁](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5587-L5599) · [tactic 的实际条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5624-L5670)

<a id="format"></a>

### 从 SM90 转到 SM100，只换编译目标够吗

DeepGEMM 的 NT 接口表示使用 A、Bᵀ。左右操作数与 scale 有不同布局：该版要求 LHS scale 做转置并达到 TMA 对齐，SM90 读取 FP32 scale，SM100 读取 UE8M0、每四个 scale 打进一个 torch.int。即便两套权重的 FP8 payload 一致，直接把 SM90 的 FP32 scale 指针传给 SM100 仍会错误地解释数据。先对小块做解码对照，再查实际分发与 kernel。[DeepGEMM 的两种 scale 合同](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/README.md#L63-L73)

<a id="kv-cache"></a>

### FlashMLA 的 sparse decode 会怎样解释一行 656 B cache

这版的 dense decode 为 SM90、MQA、BF16；sparse decode 为 SM90/SM100、MQA、FP8；dense prefill 列 SM100/MHA，sparse prefill 列 SM90/SM100/MQA。文档中的 MQA 是 K 维 576、V 维 512 的模式。打开 FP8 cache 时，一行前 512 B 是 512 个 E4M3 的 NoPE 值，随后 16 B 保存四个 FP32 scale，各管连续 128 项，最后 128 B 是 64 个仍为 BF16 的 RoPE 分量。验证时可只改第二个 scale：NoPE 第 128–255 项受影响，最后的 RoPE 区不应改变。[实际支持矩阵](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/README.md#L59-L70) · [cache 字节布局](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/README.md#L115-L125)

<a id="support"></a>

### 按 routine 和 CC 找下一个可试后端

下列分组只合并原版本中逐 CC 的完整后端集合完全相等的 routine。空栏只表示作者的表未给候选。找到候选后仍要过上面的运行时约束；不要用 CC 一列推断 installed wheel 的 JIT 路径。

| routine（同一支持向量才合并） | 原计算能力 → 作者列出的候选 | 固定表 |
|---|---|---|
| <a id="support-976b1be3e"></a>`BatchDecodeWithPagedKVCacheWrapper` | 7.5 → `fa2`；8.0, 8.6, 8.9, 9.0, 12.0 → `fa2,fa2_tc,cudnn`；10.0, 10.3 → `fa2,fa2_tc,cudnn,trtllm-gen,trtllm-native` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L503) |
| <a id="support-d69b25f10"></a>`BatchMLAPagedAttentionWrapper` | 7.5 → 该版未列；8.0, 8.6, 8.9, 12.0 → `fa2`；9.0 → `fa2,fa3`；10.0 → `fa2,cutlass,trtllm-native,cute-dsl`；10.3 → `fa2,cutlass,trtllm-native` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L506) |
| <a id="support-034c75bfa"></a>`BatchPrefillWithPagedKVCacheWrapper` | 7.5 → 该版未列；8.0, 8.6, 8.9, 12.0 → `fa2,cudnn,cudnn-native`；9.0 → `fa2,fa3,cudnn,cudnn-native`；10.0, 10.3 → `fa2,cudnn,cudnn-native,trtllm-gen,trtllm-native` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L504) |
| <a id="support-e0ebfddd4"></a>`BatchPrefillWithRaggedKVCacheWrapper` | 7.5 → 该版未列；8.0, 8.6, 8.9, 12.0 → `fa2,cudnn,cudnn-native`；9.0 → `fa2,fa3,cudnn,cudnn-native`；10.0, 10.3 → `fa2,cudnn,cudnn-native,cutlass,trtllm-native` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L505) |
| <a id="support-a7e92f5eb"></a>`add_rmsnorm_fp4quant`、`rmsnorm_fp4quant` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cute-dsl` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L525) |
| <a id="support-0dbd59a94"></a>`allreduce_fusion` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `allreduce` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L518) |
| <a id="support-6045c02f6"></a>`apply_llama31_rope`、`apply_llama31_rope_pos_ids`、`apply_rope`、`apply_rope_pos_ids`、`apply_rope_with_cos_sin_cache`、`chain_speculative_sampling`、`min_p_sampling_from_probs`、`sampling_from_logits`、`sampling_from_probs`、`softmax`、`top_k`、`top_k_mask_logits`、`top_k_page_table_transform`、`top_k_ragged_transform`、`top_k_renorm_probs`、`top_k_sampling_from_probs`、`top_k_top_p_sampling_from_logits`、`top_k_top_p_sampling_from_probs`、`top_p_renorm_probs`、`top_p_sampling_from_probs` | 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 → `cuda` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L531) |
| <a id="support-b3b0a9cc6"></a>`bmm_bf16` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cudnn,cutlass` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L512) |
| <a id="support-a9f1e37bc"></a>`bmm_fp8` | 7.5, 8.0, 8.6 → 该版未列；8.9, 9.0, 12.0 → `cudnn,cublas`；10.0, 10.3 → `cudnn,cublas,cutlass` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L509) |
| <a id="support-18c287217"></a>`chunk_gated_delta_rule` | 7.5, 8.0, 8.6, 8.9, 12.0 → 该版未列；9.0, 10.0, 10.3 → `flashinfer,fla` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L557) |
| <a id="support-3851fbf64"></a>`cutlass_fused_moe`、`gemm_fp8_nt_groupwise`、`group_gemm_fp8_nt_groupwise` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cutlass` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L507) |
| <a id="support-ef7d15f5f"></a>`fused_add_rmsnorm`、`fused_add_rmsnorm_quant`、`gemma_fused_add_rmsnorm`、`gemma_rmsnorm`、`rmsnorm`、`rmsnorm_quant` | 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 → `cute-dsl` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L519) |
| <a id="support-08a7d22b6"></a>`gated_delta_rule_decode`、`gated_delta_rule_mtp` | 7.5, 8.0, 8.6, 8.9 → 该版未列；9.0, 10.0, 10.3 → `flashinfer,triton`；12.0 → `triton` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L555) |
| <a id="support-068de225d"></a>`mla_rope_quantize_fp8`、`rope_quantize_fp8`、`rope_quantize_fp8_append_paged_kv_cache` | 7.5, 8.0, 8.6 → 该版未列；8.9, 9.0, 10.0, 10.3, 12.0 → `cuda` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L551) |
| <a id="support-76226f389"></a>`mm_bf16` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cudnn,cutlass,tgv` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L511) |
| <a id="support-38731b0e5"></a>`mm_fp4` | 7.5, 8.0, 8.6, 8.9, 9.0 → 该版未列；10.0, 10.3 → `cudnn,trtllm,cutlass`；12.0 → `cudnn` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L510) |
| <a id="support-d1ddb2df3"></a>`moe_a2a_dispatch_combine` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `moe_a2a` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L517) |
| <a id="support-66db159a0"></a>`mxfp4_quantize`、`mxfp8_quantize`、`nvfp4_batched_quantize`、`nvfp4_quantize` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cuda` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L527) |
| <a id="support-cb9f08088"></a>`selective_state_update` | 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 → `flashinfer,triton` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L554) |
| <a id="support-def8b7788"></a>`trtllm_fp4_block_scale_moe`、`trtllm_fp8_block_scale_moe`、`trtllm_fp8_per_tensor_scale_moe` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `trtllm` | [原表行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/README.md#L513) |

[返回GEMM 和注意力 专题](target-selection.md#flashinfer-dispatch) · [GPU Wiki 目录](../../README.md)

<a id="split-lse"></a>

### 同一行拆成两份 KV，如何合并，attention sink 会改变哪个输出？

FlashMLA 这个 combine 以 base-2 局部 LSE 为输入。对每个分片已归一化的输出 Oᵢ，先算 G=log₂(Σ2ᴸⁱ)，再用权重 2^(Lᵢ−G) 加权。例：两份局部 LSE 为 0 和 1，标量 O 为 3、9，合成 7；直接平均会得 6。返回的 LSE 转为自然对数 ln(3)。若另给自然对数为 0 的 sink，只在输出权重的分母加 1，合成 21/4=5.25。源码先写返回的 LSE 再处理 sink，返回值仍为 ln(3)。所有局部 LSE 都为 −∞ 时，原分支写入 +∞ 哨兵，分片权重为零。只有一个 split 时 combine 跳过，由前一 kernel 写出结果。[单 split 退回](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L36-L41) · [底数、全空约定和 sink 顺序](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L73-L117) · [分片积加](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L126-L145)。

调度器的 dense 路径取真实 KV 长度；sparse 路径优先用每请求的 topk_length，若有额外 top-k 集合，先补齐前一组的 block 边界。多请求共用一次发射要按记录的请求和 block 区间取局部结果。[两种实际长度](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/get_decoding_sched_meta/get_decoding_sched_meta.cu#L28-L54) · [请求区间与前缀](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/get_decoding_sched_meta/get_decoding_sched_meta.cu#L62-L101)。

<!-- end split-lse -->

<a id="promotion"></a>

### Hopper 的一组 FP8 部分和何时乘上两个操作数的 scale？

DeepGEMM 的 SM90 1D×2D 路径固定 BLOCK_K=128。一个 K block 内按 WGMMA::K 发多条指令，commit 后 wait<0>，只对需写入的片段乘 A 行 scale 与 B block scale，加到独立的 FP32 final_accum。B 跨 granularity 边界时，按片段选择两组 B scale。两个 K block 未缩放和为 1、2，scale 乘积为 1、4 时，结果应为 9；到末尾统一乘 4 会得 12。累加器内部有效位数需要另外设计数值实验。[每 128 通道的 gate](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L53-L61) · [WGMMA 与 promotion](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_fp8_gemm_1d2d.cuh#L301-L346)。

<!-- end promotion -->

<a id="grouped-axes"></a>

### 专家 token 数不在主机上，怎么选择 contiguous、masked 或 K-grouped？

固定 DeepGEMM 的 M-grouped contiguous 沿 M 拼不同专家的 token，各段按库的 M 对齐补齐，N/K 固定。若两专家各有 3/5 行，第二段起点须按第一段补齐后的长度计算。masked 在预分配内按 mask 计算有效部分，适合 graph 复放时主机不知道各专家 token 数的情形。训练权重梯度另有 K-grouped，沿 K 分组、固定 M/N。比较两种实现要分别核专家索引、填充行和每组有效输出。[M-grouped、K-grouped 与 masked](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/README.md#L78-L88)。

<!-- end grouped-axes -->
