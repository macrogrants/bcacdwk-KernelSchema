# E50008　attention 后端选择和 split-KV 合并

FlashMLA split merge 的输入 LSE 为 log2。对 split 的 (L_i,O_i) 取 m=max L_i，w_i=2^(L_i−m)，先求 O=Σ(w_i O_i)/Σw_i，再将 (m+log2 Σw_i)×ln2 写到输出 LSE。若有 sink，用它增加输出归一分母；该入口已写的自然对数 LSE 保持先前值。L=(0,1)、O=(3,9) 时 O=7、LSE=ln3；另加零 logit sink，O=5.25、LSE 仍 ln3。

适用条件为 CUDA C++，FlashInfer/FlashMLA 本文列出版本；设备 CC 与操作支持矩阵。

<a id="contract"></a>

## 输入和验证

判断某个 routine 在目标 CC 上实际走到哪条后端时，不能只看文档支持表，还须结合当前修订的源码分派开关、运行时参数检查（如 packed payload 的逻辑 K、N/K 对齐、scale 与输出容器）以及 wheel 实际链接的内核。

<a id="runtime"></a>

## 为什么在 CC 10.3 上，同一张支持表不能证明两个后端都能走专用 GEMM

在 FlashInfer `0cb2bc9b` 中，C++ CUTLASS runner 按 CC 进入 SM103 JIT，列出 `M=128`、`N=128/192/256`、`K=768` 配 FP16/BF16 输出共 6 种组合；wrapper 从 packed FP4 宽度还原逻辑 K，并分别检查 N/K 整除及输出/scale 形状。相反，同一版本的 CuTe DSL 代码虽保留了 SM103 tactic 枚举，但先将 `Sm103Kernel` 设为 `None`，而分派条件要求 `sm_version == 103` 且 `Sm103Kernel` 非空，因此该专用列表实际上不可达。这两条源码事实都只约束静态可达性，不代替运行期确认用户 wheel 选中的 tactic。

<a id="support"></a>

## 按 routine 和 CC 找下一个可试后端

| routine（同一支持向量才合并） | 原计算能力 → 作者列出的候选 |
| --- | --- |
| `BatchDecodeWithPagedKVCacheWrapper` | 7.5 → `fa2`；8.0, 8.6, 8.9, 9.0, 12.0 → `fa2,fa2_tc,cudnn`；10.0, 10.3 → `fa2,fa2_tc,cudnn,trtllm-gen,trtllm-native` |
| `BatchMLAPagedAttentionWrapper` | 7.5 → 该版未列；8.0, 8.6, 8.9, 12.0 → `fa2`；9.0 → `fa2,fa3`；10.0 → `fa2,cutlass,trtllm-native,cute-dsl`；10.3 → `fa2,cutlass,trtllm-native` |
| `BatchPrefillWithPagedKVCacheWrapper` | 7.5 → 该版未列；8.0, 8.6, 8.9, 12.0 → `fa2,cudnn,cudnn-native`；9.0 → `fa2,fa3,cudnn,cudnn-native`；10.0, 10.3 → `fa2,cudnn,cudnn-native,trtllm-gen,trtllm-native` |
| `BatchPrefillWithRaggedKVCacheWrapper` | 7.5 → 该版未列；8.0, 8.6, 8.9, 12.0 → `fa2,cudnn,cudnn-native`；9.0 → `fa2,fa3,cudnn,cudnn-native`；10.0, 10.3 → `fa2,cudnn,cudnn-native,cutlass,trtllm-native` |
| `add_rmsnorm_fp4quant`、`rmsnorm_fp4quant` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cute-dsl` |
| `allreduce_fusion` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `allreduce` |
| `apply_llama31_rope`、`apply_llama31_rope_pos_ids`、`apply_rope`、`apply_rope_pos_ids`、`apply_rope_with_cos_sin_cache`、`chain_speculative_sampling`、`min_p_sampling_from_probs`、`sampling_from_logits`、`sampling_from_probs`、`softmax`、`top_k`、`top_k_mask_logits`、`top_k_page_table_transform`、`top_k_ragged_transform`、`top_k_renorm_probs`、`top_k_sampling_from_probs`、`top_k_top_p_sampling_from_logits`、`top_k_top_p_sampling_from_probs`、`top_p_renorm_probs`、`top_p_sampling_from_probs` | 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 → `cuda` |
| `bmm_bf16` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cudnn,cutlass` |
| `bmm_fp8` | 7.5, 8.0, 8.6 → 该版未列；8.9, 9.0, 12.0 → `cudnn,cublas`；10.0, 10.3 → `cudnn,cublas,cutlass` |
| `chunk_gated_delta_rule` | 7.5, 8.0, 8.6, 8.9, 12.0 → 该版未列；9.0, 10.0, 10.3 → `flashinfer,fla` |
| `cutlass_fused_moe`、`gemm_fp8_nt_groupwise`、`group_gemm_fp8_nt_groupwise` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cutlass` |
| `fused_add_rmsnorm`、`fused_add_rmsnorm_quant`、`gemma_fused_add_rmsnorm`、`gemma_rmsnorm`、`rmsnorm`、`rmsnorm_quant` | 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 → `cute-dsl` |
| `gated_delta_rule_decode`、`gated_delta_rule_mtp` | 7.5, 8.0, 8.6, 8.9 → 该版未列；9.0, 10.0, 10.3 → `flashinfer,triton`；12.0 → `triton` |
| `mla_rope_quantize_fp8`、`rope_quantize_fp8`、`rope_quantize_fp8_append_paged_kv_cache` | 7.5, 8.0, 8.6 → 该版未列；8.9, 9.0, 10.0, 10.3, 12.0 → `cuda` |
| `mm_bf16` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cudnn,cutlass,tgv` |
| `mm_fp4` | 7.5, 8.0, 8.6, 8.9, 9.0 → 该版未列；10.0, 10.3 → `cudnn,trtllm,cutlass`；12.0 → `cudnn` |
| `moe_a2a_dispatch_combine` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `moe_a2a` |
| `mxfp4_quantize`、`mxfp8_quantize`、`nvfp4_batched_quantize`、`nvfp4_quantize` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `cuda` |
| `selective_state_update` | 7.5, 8.0, 8.6, 8.9, 9.0, 10.0, 10.3, 12.0 → `flashinfer,triton` |
| `trtllm_fp4_block_scale_moe`、`trtllm_fp8_block_scale_moe`、`trtllm_fp8_per_tensor_scale_moe` | 7.5, 8.0, 8.6, 8.9, 9.0, 12.0 → 该版未列；10.0, 10.3 → `trtllm` |

<a id="split-lse"></a>

## 同一行拆成两份 KV，如何合并，attention sink 会改变哪个输出

FlashMLA 这个 combine 以 base-2 局部 LSE 为输入。对每个分片已归一化的输出 Oᵢ，先算 G=log₂(Σ2ᴸⁱ)，再用权重 2^(Lᵢ−G) 加权。例：两份局部 LSE 为 0 和 1，标量 O 为 3、9，合成 7；直接平均会得 6。返回的 LSE 转为自然对数 ln(3)。若另给自然对数为 0 的 sink，只在输出权重的分母加 1，合成 21/4=5.25。源码先写返回的 LSE 再处理 sink，返回值仍为 ln(3)。所有局部 LSE 都为 −∞ 时，原分支写入 +∞ 哨兵，分片权重为零。只有一个 split 时 combine 跳过，由前一 kernel 写出结果。

<a id="detail-5"></a>

调度器的 dense 路径取真实 KV 长度；sparse 路径优先用每请求的 topk_length，若有额外 top-k 集合，先补齐前一组的 block 边界。多请求共用一次发射要按记录的请求和 block 区间取局部结果。

<a id="promotion"></a>

## Hopper 的一组 FP8 部分和何时乘上两个操作数的 scale

DeepGEMM 的 SM90 1D×2D 路径固定 BLOCK_K=128。一个 K block 内按 WGMMA::K 发多条指令，commit 后 wait<0>，只对需写入的片段乘 A 行 scale 与 B block scale，加到独立的 FP32 final_accum。B 跨 granularity 边界时，按片段选择两组 B scale。两个 K block 未缩放和为 1、2，scale 乘积为 1、4 时，结果应为 9；到末尾统一乘 4 会得 12。累加器内部有效位数需要另外设计数值实验。

<a id="grouped-axes"></a>

## 专家 token 数不在主机上，怎么选择 contiguous、masked 或 K-grouped

固定 DeepGEMM 的 M-grouped contiguous 沿 M 拼不同专家的 token，各段按库的 M 对齐补齐，N/K 固定。若两专家各有 3/5 行，第二段起点须按第一段补齐后的长度计算。masked 在预分配内按 mask 计算有效部分，适合 graph 复放时主机不知道各专家 token 数的情形。训练权重梯度另有 K-grouped，沿 K 分组、固定 M/N。比较两种实现要分别核专家索引、填充行和每组有效输出。

<a id="wrapper-errors"></a>

## 计划成功，为什么真实输入仍被拒绝

输入端执行的 dtype、stride、头数、scale 和后端条件，要结合调用时的配置分开检查。

<a id="detail-9"></a>

## 沿 FA 版本比较注意力，哪些是算法合同而哪些是架构优化

固定 Q/K/V 形状、causal mask、精度与输出，按 K/V tile 流式算分数和 online softmax，无须在 HBM 保存整张 N² 分值。各块保留 m、l 和输出累加，最大值改变时重新缩放既有项；可用 exp2 计算时须同时转换指数底。FA2 的线程分工、Hopper 的异步 WGMMA/TMA、Blackwell 的 TMEM/流水分属实现层；取单一案例的 TFLOP/s 或近似指数误差不代表所有 head_dim。

<a id="detail-10"></a>

## 为什么 paged KV 的 page、GQA 和压缩比需要分开

页表将逻辑 token 位置映射到物理页及页内偏移，最后页的有效长度和碎片不等于有效元素数。split-KV 并行处理序列分片后应合并已对齐最大值的 softmax 状态；GQA 的若干 query heads 共用较少 KV heads。scale、索引、metadata、稀疏度和对比基线须逐项计。

<a id="detail-11"></a>

## 专家、量化和通信的速度应以哪个输入与输出为基线

EP 分派 token 到专家，TP 切参数/矩阵轴。top-k 后的权重、路由计数、group GEMM 顺序、all-gather 编码和 scale 布局都会改变实际数据；跨 rank 需核收发、路由及合并时序。FP8/FP4 输入的组宽、块 scale 与输出累加类型决定可用 kernel，不把按位宽估计的网络字节减少当作端到端收益。旧跨项目百分数只作历史线索。

<a id="detail-12"></a>

## GDN 与线性 attention 的状态输出是什么

随 token 递归更新的 state 与当次输出应同时对正确性；prefill 分 chunk 并行、随后 chunk 间传递状态，与 T=1 decode 的计量边界不同。

<a id="detail-13"></a>

## 系统 profiler 与单核报告怎样贯通

Nsight Systems 看 host/device 时间线、launch 与通信重叠；PyTorch Profiler 关联 operator/shape 和 CPU/GPU 活动；flame graph 的调用栈样本有自己的时间分母。确定热点 kernel 的具体 action 后才读取 NCU 指标，不能由训练端到端图推单指令时延。

<a id="detail-14"></a>

## Tensor Parallel 中 GEMM+AllReduce 的 two-shot 缩短哪一段

各 rank 对权重分片计算部分输出，交换与归并符合相应分块协议后才可消费最终值。另一份只有标题的 Meetup 索引不能补出这些条件。

<a id="detail-15"></a>

## 可否把 gate、up 和输出量化一次写出

同一 X 分别乘 W_gate、W_up，保留两份独立 accumulator，K 归约都结束后计算 SiLU(gate)×up。RMSNorm 还需要整归一化轴的平方和、epsilon，再按分组求量化 scale 和舍入。可省中间 HBM 读写，但额外寄存器、TMEM、shared 和跨 CTA 归约可能压缩驻留。

<a id="detail-16"></a>

## FP8 MoE 的 dispatch 和 combine 核哪些槽

routing 指定 token→expert 和权重；dispatch 将 token 与所需 scale 布局配到专家，gate/up→SwiGLU→down 后按权重累加返回原 token 顺序。shape、有效 token、scale、workspace 和专家 ID 要保持对应，热门专家容易产生尾波。旧 B200 例未给通用最优配置，两份 gate/up 的 TMEM 累加也各占资源。

<a id="fa-evolution-scope"></a>

## GPU 上 attention 的 N² 问题是计算量还是存储量

QKᵀ 与 PV 仍保留按有效 query/key 长度定义的矩阵工作，传统实现还把 score 和 softmax probability 大矩阵写回 HBM。FlashAttention 的 tile 流式方法主要移除这些 N² 中间读写，输入输出 HBM 流量、片上 SRAM 容量和实际执行的 FLOP 要分别算。作者以 Ampere/A100 说明层级，不能将该卡带宽与另一 GPU 的 TFLOP/s 混合。

<a id="fa-evolution-online"></a>

## 多个 K/V tile 的 softmax 与后向重算怎样配

各行保留最大 m、归一分母 l 与带权输出累加 o。接收新块先求双方 max，新 m 下将旧 l、o 乘 exp(m_old−m_new)，再加新贡献，最后 o/l。示例两块分母 2、1.25，最大值 ln2、ln4，合并是 2×0.5+1.25=2.25。块内 score、P 和输出融合；对 mask 行、空行及末块应定义一致。反向保留需要的 LSE/输出后重算概率，交换额外计算与 HBM 存储。IO 复杂度的模型依赖 tile 容量、dtype、N 与头维；旧论文速度仅在其原卡与输入成立。

<a id="fa-evolution-fa2"></a>

## 为什么 split-Q 和 split-K 会改变同步与并行度

将不同 query 行交给不同 warp/块，允许共享 K/V 而每个 warp 负责较独立的输出；若拆同一 query 的 K 段，则各段得到各自输出和 softmax 统计，需要共同最大值下的归并。FA2 还调循环顺序使序列维可供并行，减少非 matmul 归一操作；causal 三角区要按 tile 的真实交集跳过/掩码，不能把全矩阵与 causal 工作量互换。

<a id="fa-evolution-fa3"></a>

## Hopper 的 producer/consumer 与两个计算 warpgroup 如何重叠

TMA 搬 global→shared，WGMMA 按其 warpgroup 约束异步计算，softmax 的标量/SFU 吞吐与 tensor pipe 不对称。ping-pong 可让一个 warpgroup 的 softmax 同另一个的矩阵乘在适当依赖下重叠。intra-warpgroup 重排还需守住当前 QK 完成、P 就绪和 V 消费，不能仅因“异步”便并行读取未完成值。FP8 的动态范围、scale、累加精度与 incoherent processing 另作数值验证。

<a id="fa-evolution-fa4"></a>

## Blackwell 的 TMEM、双 CTA 和指数近似各解决什么

FA4 的调度将 TMA、Tensor Core 的 tcgen05 工作、softmax、校正与 epilogue 分配给不同角色，D accumulator 的 TMEM→register drain 与复用需显式协议。双 CTA/cluster 的以谁发射、谁完成与谁能读写分别核。后向需处理 dQ/dK/dV 的所有者、累加/原子和并行归约，不能从一个前向源窗推断。指数近似/条件 rescale 可减少非 matmul 成本，但会改变极值/分布下的误差，应以完整数据范围复核。CuTe DSL 只是表达和编译路径，实际指令、吞吐及正确性分别需成对原证。

<a id="flashinfer-paged-merge"></a>

## 两段 KV attention 的部分状态怎样组合

区分 prefill（多 query）和 decode（少 query、大 KV）。对于不相交 KV 段，每段可返回加权输出及 LSE；用整体 max 或 logaddexp 对齐分母后再按权重合并，不能直接平均两个归一化输出。相同 cache 即使拆成不同工作量，也应对同一参考值与位置/mask。

<a id="flashinfer-cubins-artifact"></a>

## 为什么同名 cubin 仍要核 pipeline hash、内容哈希和目标

旧接口以 FlashInferSetCubinCallback 注册 callbackGetCubin(path,sha256)。生成侧把 pipeline hash、具体 kernel 配置及名称组合成相对路径；加载侧先取本地 cache/cubins 候选，校验请求的 SHA，必要时按配置仓库取同一预编译工件，再交给 CUDA Driver。路径哈希与工件内容 SHA 不同；缺文件、哈希不符、目标或 ABI 不匹配都应保留真实原因。不要以另一个版本同文件名替换。

<a id="flashinfer-cubins-jit"></a>

## JIT 做到哪一步才可声称某配置能运行

JIT 根据实际目标、dtype、tile/功能和宿主工具链选择/构建包装。生成配置、缓存命中、加载 module 与真正 launch 是四个阶段。

<a id="fmha-bf16-fp8"></a>

## fmha_bf16_fp8

Q 是 BF16，KV 采用 FP8。把 cache 的类型改对后仍需保留 bmm1 和 bmm2 缩放的位置与可选窗口。

<a id="fmha-fp8"></a>

## fmha_fp8

全 FP8 输入，分别复原用于 QK 和 PV 的 scale。输出 buffer 与可选 LSE 各自按要求写回。

<a id="fmha-mxfp8-qkv"></a>

## fmha_mxfp8_qkv

Q/K/V 各有自己的 scale 张量，沿相应逻辑 K 维按 32 展开；V 还可有独立的页表。只改变 V scale，应先观察输出而非 QK 的归一分母。原位写指定输出，返回 None。

<a id="fmha-nvfp4-kv"></a>

## fmha_nvfp4_kv

分别按 K 和 V 的布局解两侧 NVFP4 和 K16 scale；参考还会在指定路径将量化输入 clamp 到 ±448 并转换 E4M3。不要用 FP4 payload 的字节布局代替 V 的 stride。

<a id="fmha-nvfp4-qkpv"></a>

## fmha_nvfp4_qkpv

QK、概率的 pv_mode 转换、PV 是不同环节。输出写回/返回 out；该题验收含性能豁免，不提供与其他已认证结果相同的性能保证。返回输出 tensor。

<a id="b200-prefill-length"></a>

## 同标称 1024 的 paged 与 ragged prefill，可以用同一个有效长度吗

B200 的 Llama paged 例为 B=1、Q/KV heads=64/8、D=128、BF16 causal、page size=16。随机实际长度为 103，KV 有 7 个有效页索引。fa2、cuDNN、trtllm-gen 各得 11.616、20.448、10.416 µs；fa3 被版本对 CC 10.0 的检查跳过。ragged 的 DeepSeek 例是 B=16、Q/KV heads=128/128、QK/VO 维度=192/128，平均实际长度 327，fa2/CUTLASS/cuDNN 得 507.7125/515.7455/291.505 µs。它们的工作量不同。原命令允许 refcheck 的结果不匹配后继续运行；先核具体样本的输出，再用这些窗口比较后端。该版还把旧名 trtllm-gen-native 重定向到 trtllm-native。

<a id="laptop-stages"></a>

## 同一份 attention 的第二个 stage 会改变哪一种 split 的时间

RTX 3080 Laptop 的这些作者命令均热身 1 次、计 10 次。普通 split-Q 和让 Q/K/V 共用 shared 的 split-Q，在 D=64 下改变 stage 后的方向可以不同。D=512 的标题写 H=48，实际命令和打印配置都为 H=8，表里取后两者。要检验误差需从 reference 比对全张量。

<a id="detail-32"></a>

| 实际配置 | 实现 | 一级 ms | 二级 ms |
| --- | --- | --- | --- |
| B=1, H=8, N=8192, D=64 | mma(split-q+stage1/2) | 3.462291 | 3.658915 |
| B=1, H=8, N=8192, D=64 | mma(split-q+share-qkv+stage1/2) | 2.551699 | 2.532172 |
| B=1, H=48, N=8192, D=64 | mma(split-q+stage1/2) | 23.505139 | 24.225831 |
| B=1, H=48, N=8192, D=64 | mma(split-q+share-qkv+stage1/2) | 17.338157 | 17.652464 |
| B=1, H=8, N=8192, D=512 | mma(split-q+tiling-qk+stage1/2) | 48.775554 | 47.503424 |

<a id="detail-33"></a>

## Orin 上 isolated prefill 和端到端 FA2 改动会给相反信号吗

同文隔离 batch=1、16 heads、D=128、S=420 的 prefill 给 TRT-LLM 0.075、cuDNN 0.127、FA2 0.306 ms。作者另试不传 attn_mask、传 is_causal=True，叙述得到 0.076 ms。端到端 27% 的基线含框架调度和实际后端，两组数字各保留其基线和版本。FlashInfer 一行仅标 TBD，保留未测。

<a id="detail-34"></a>

## 420 token 的端到端响应与单个 attention tile 该如何配对

wall-x 3B BF16、640×480 的一张图、VQA、最多生成 64 token，3 次热身、10 次测量、GPU 1300.5 MHz。SDPA→FA2 的时延 8681±109→6360±25 ms，吞吐 7.4→10.1 tok/s，峰值显存 8.19→8.14 GB。RTX 5090 的 59.8 tok/s 是另一系统；不能拿跨卡速度比证明某种 tile 或缓存的贡献。作者按 Orin 的 16 SM、4 MB L2 与约 204 GB/s 规格讨论 420×420 个 FP16 分值（约 344.5 KiB），以及多模态 RoPE 生成的非连续 Q/K 可能多一次 contiguous 拷贝。以下依次是作者报告的 L2 read hit、SM throughput 和 occupancy，生产工具版本与报告未提供。

<a id="detail-35"></a>

| Kernel Type | L2 Read Hit | SM Throughput | Occupancy |
| --- | --- | --- | --- |
| Prefill (head_dim=96) | 64.9% | 28% | 16.5% |
| ViT (head_dim=96) | 95.9% | 64.2% | 16.9% |
| Decode splitkv | 11.5% | 7.3% | 10% |

<a id="detail-36"></a>

## 切换 mask 与编译后端时，哪个 prefill 数能复用

作者称 TRT-LLM 包含 180 个 SM8.7 专用 cubin，开源 FA2 v2.8.3 采用通用 sm8x 模板，两个来源的编译方式和布局优化不同。隔离 B=1、16 heads、D=128、S=420 时，TRT-LLM FMHA / cuDNN SDPA / 开源 FA2 分别 0.075/0.127/0.306 ms。去掉 attn_mask 并设 is_causal=True 时另报 0.076 ms。FlashInfer 只列通过架构环境变量尝试的 Python 入口，时长 TBD。作者称整轮 attention 仅占 GPU 时间约 1.4%，并估计单换 cubin 节省约 20 ms；全模型 27% 的下降不能仅按这组单核数归因。

<a id="detail-37"></a>

## 为什么 GDN 单 token 解码和 chunk prefill 要分别选择计算

解码的状态矩阵乘向量只沿一个新 token 更新，字节/算术比和可用 batch 通常限制 TC 利用；这不是指令禁止。旧 B200 记录 CuTe 的 B=1/64/256 约 0.3%/19%/95% 带宽，B=256 约 7600 GB/s，相对 8000 为 95%；B=64 另列 Triton 1518、CuTe 1302 GB/s，属各自对照。prefill 可把块内 token 合成 GEMM、块间延续状态。chunk_delta_h 中状态更新有真实依赖，TMA load、MMA 与输出各需对应完成信号。旧材料的 cuTile/Triton 入口不是此 CuTe 编程实现的直接依据。

<a id="vector-io"></a>

## FlashMLA 的 SM80 和 SM100 向量读写各接收什么

SM80 的 KU_LDG_128 要求 global 地址与结果缓冲的类型分别是指针或数组，并将两个 64 位输出交给 v2.u64，合 16 B。SM100 的 KU_LDG_256 对两侧施加同样的类别检查，改由 v4.u64 产生四个 64 位结果，共 32 B；KU_STG_256 从源缓冲取四个 64 位值写 global，也同时检查源和目标类别。传一个普通 64 位标量会在宏展开处被拒。指针类型通过后还需满足实际地址对齐和可访问范围。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E50008-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[BF16/FP16 与逐 token/head FP8 FMHA 的可见输出](E50002-fmha-normalization-and-outputs.md) · [paged KV、latent cache 和有效 token](E50003-paged-kv-and-latent-cache.md) · [attention 形状、类型和编译特化](E50031-attention-kernel-specializations.md) · [按 CTA group 与 SS/TS 选峰值 · execution-precision](../../microbench/nvidia/b300/tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#execution-precision)
