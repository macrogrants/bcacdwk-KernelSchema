# CUDA C++

[编程目录](../README.md) › [cuda-cpp](README.md)

按需要核对的合同或问题分组进入；附带 `.tsv` 表的条目可直接按操作名、分支或形状筛行。

[量化 GEMM、attention、MoE 与状态](#numeric) · [启动、访存、同步与通信](#execution) · [编译分派、设备库与张量准入](#libraries) · [转换、正确性和性能窗口](#results) · [同一输入的计时数据](#timings)

<a id="numeric"></a>

## 量化 GEMM、attention、MoE 与状态

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E50001 MXFP4 的 alpha、旧 C 和尾行如何写入 D？](E50001-mxfp4-gemm-writeback.md) | E2M1 packed A/B、K32 scale、M129/N128/K256，查 BF16 写回和 K64/K256 分派。 |
| [E50002 分页 FMHA 给了 sink、LSE 缓冲后写什么、返回什么？](E50002-fmha-normalization-and-outputs.md) | SM103 的 BF16、FP16 与逐 token/head E4M3 KV。两把零分数 key、V=(2,6)，核 log2 LSE。 |
| [E50003 逻辑 KV 位置如何映到页表、latent cache 或 top-k 索引？](E50003-paged-kv-and-latent-cache.md) | 用 cu_seqlens_q、page size、有效 KV 长度与 Q/KV 头数对照两个不同物理页；另见 [cascade 原位 merge_state 的非 FP32 LSE 与 stride-2 mask](E50003-paged-kv-and-latent-cache.md#fi-trace-merge-state-in-place-h32-d128)。 |
| [E50003 表 · KV 页表与轴检查](E50003-predicates.tsv) | 145 行。按 operation 查 batch page table、Q/K/V 维度及触发 ValueError 的分支。 |
| [E50004 把 MoE 路由分数移到 FC2 后，哪个 BF16 输出会变？](E50004-bf16-moe-routing-and-rounding.md) | L20D 的 SwiGLU，单路 score=0.3 可核 0.330078125。双路按 FP32 合并后写回。 |
| [E50004 表 · MoE 路由检查](E50004-predicates.tsv) | 26 行。按 _validate_topk_ids 等入口查 top-k 张量、连续性和 expert 数要求。 |
| [E50005 低精度 MoE 怎样定位 expert，并核对 gather/scatter 写回？](E50005-quantized-moe-expert-dispatch.md) | 以 (token,top-k 路,expert,score) 为键，给两个 expert 不同权重，并覆盖空 expert 与 FP8/FP4 scale。 |
| [E50005 表 · 低精度 expert 准入](E50005-predicates.tsv) | 23 行。查 _validate_expert_map 的连续性、W4A16 activation 及拒绝条件。 |
| [E50006 Grouped GEMM 如何从全局 tile 找到本组可写的行？](E50006-grouped-gemm-tiles-and-mask.md) | 用各组 M/N 的 tile 前缀和选组，核对 masked M_actual、尾块与持久 CTA 的步长；另见 [5 个 tile 的分组调度表需 48 B](E50006-grouped-gemm-tiles-and-mask.md#grouped-workspace) · [例 47 的五种调度模式及各自分母](E50006-grouped-gemm-tiles-and-mask.md#streamk-original-timings)。 |
| [E50006 表 · Grouped GEMM 的设备与形状检查](E50006-predicates.tsv) | 15 行。以 fused NVFP4 gather/finalize 的具体操作名查 CUDA device 与 major 限制。 |
| [E50007 FP8、MXFP4、NVFP4 的 A/B scale 沿哪个轴广播？](E50007-quantized-gemm-scale-contracts.md) | 列出两侧 shape/stride，单改一个 K 组。区分 K32、K16 与二维 blockwise scale。 |
| [E50007 表 · 分组 scale 与主序条件](E50007-predicates.tsv) | 257 行。按 GEMM 变体查 masked NT 的 B major、block_size 和 scale 输入。 |
| [E50008 FlashMLA 合并两段 KV 时怎样换算 LSE、加入 sink？](E50008-attention-backends-and-split-kv.md) | split 输入 log2 LSE=(0,1)、O=(3,9)，先合并、再写自然对数 LSE。各 attention 后端另查准入。 |
| [E50008 表 · attention 后端分支](E50008-predicates.tsv) | 689 行。按实现与 active condition 查 mask、GQA、输出 layout 或报错。 |
| [E50009 GDN、KDA 的下一个请求该读取哪份状态？](E50009-recurrent-state-updates.md) | 把 prefill/chunk 与 decode/MTP 接起来核 slot、final_state、卷积历史和 padding。 |
| [E50009 表 · 状态张量与 chunk 准入](E50009-predicates.tsv) | 165 行。以 ChunkKDAFunction.forward、cp_delta_rule_dsl_sm90 查头数与 cp_chunk_len。 |
| [E50010 KV tile 从 128 增至 256，84.8→92.4 µs 测了哪一段？](E50010-attention-timing-windows.md) | B300 148 SM，CUDA 13.2，1 CTA/SM 的 FP8 attention 热端到端窗口；另见 [H20-3e/GB200 KDA decode 状态布局](E50010-attention-timing-windows.md#kda-decode-fla-layouts) · [FlashMLA 的 5、2.5、9 µs 三种计时窗](E50010-attention-timing-windows.md#flashmla-kernel-timer)。 |

<a id="execution"></a>

## 启动、访存、同步与通信

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E50011 怎样分别观察 stream 上的提交、执行完成与异步错误？](E50011-stream-event-and-launch-status.md) | 同一设备按 launch、cudaGetLastError、event record/wait、synchronize 的顺序核返回。 |
| [E50012 线程、寄存器或 shared 谁限制可驻留 CTA？](E50012-occupancy-and-launch-geometry.md) | B300 256 threads/block，128/40 regs/thread 两例，用 occupancy API 核分配粒度与 shared 预留；另见 [例 95 的 green context 分区粒度与 cluster 驻留](E50012-occupancy-and-launch-geometry.md#green-partition)。 |
| [E50013 数组切片还能用 float4 吗，最后几个元素谁处理？](E50013-aligned-vector-io-and-tails.md) | 浮点元素数 n、16 B 对齐与切片 offset，核 n//4 个主循环向量及标量尾部。 |
| [E50013 表 · 访问形状、dtype 与尾部条件](E50013-predicates.tsv) | 107 行。以操作名找 rank、元素类型、packed 宽度及失败分支。 |
| [E50014 哪个 atomic scope 能把已写的 payload 交给消费者？](E50014-atomic-order-and-memory-scope.md) | 同一 flag 配 release/acquire，明确地址空间、参与 GPU/host 与返回旧值的读改写。 |
| [E50015 8 个 BF16 怎样填 NCCL count，何时能复用注册缓冲？](E50015-nccl-counts-registration-and-completion.md) | count=8、16 B，NET v11 的 connect/accept、空 request 重试、test 与可选 iflush；另见 [multimem 的多设备 backing 与 VA](../ptx/E80004-barriers-fences-and-memory-orders.md#multimem-code-and-address)。 |
| [E50016 NIXL 请求、NCCL GIN 信号和设备窗口怎样判完成？](E50016-transport-signals-windows-and-errors.md) | GPUNetIO 05e4243f 在 prepare 时选 stream。GIN 以接收 CTA 的 signalIndex 和 rank 数计数。 |
| [E50029 NCCL 怎样按拓扑、协议与环境设置筛选可用通道？](E50029-nccl-topology-protocol-and-environment.md) | 给定 communicator 的 rank、GPU/NIC、PCIe/NVLink 拓扑，核 LL、LL128、Simple 与初始化选择。 |
| [E50029 表 · NCCL 环境默认值](E50029-environment.tsv) | 77 行。按 environment 或 accessor_suffix 查实现读取的 default，例如 NCCL_CREATE_THREAD_CONTEXT。 |

<a id="libraries"></a>

## 编译分派、设备库与张量准入

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E50017 CUTLASS 的生成候选何时真正进入 manifest？](E50017-cutlass-kernel-registration-and-targets.md) | 按修订、Toolkit、架构门、生成、过滤与 can_implement 查。SM103 config 的 nvcc 门从 12.9 起。 |
| [E50017 表 · 生成与 manifest 过滤](E50017-cutlass-manifest.tsv) | 243 行。按 implementation_revision、generator 和 toolkit_and_gate 读 accepted_filtered。 |
| [E50018 static_assert 拒绝了哪个输入或特化？](E50018-cutlass-template-preconditions.md) | 展开 CUTLASS 的 target、dtype、major、alignment、tile。M128/N24 的单 CTA SS 与 TS 准入不同。 |
| [E50019 Thrust 的 transform 与 reduce 在哪段区间读写？](E50019-thrust-iterator-and-policy-overloads.md) | 选 host/device policy，核半开区间 [first,last)、输出容量、初值及返回迭代器或标量。 |
| [E50020 CCCL 类型和资源可在哪个 host/device 目标上使用？](E50020-cccl-types-and-device-compilation.md) | 给出具体 type trait、allocator、scope 与编译目标，核特化及 negative test 的条件。 |
| [E50025 设备库调用要准备多少 workspace，成功后在哪里读结果？](E50025-library-api-arguments-and-results.md) | 查普通与 Llama 3.1 RoPE（原位或新张量）、TopK/TopP/min_p 采样、FP4/FP8 量化的 API、参数、返回与样本形状。 |
| [E50030 CUB 的 DeviceScan 或 DeviceReduce 何时分配临时存储？](E50030-cub-temporary-storage-and-collectives.md) | 先以空 d_temp_storage 查询 bytes，再以相同 dtype、元素数、policy 与 stream 发射；另见 [DoubleBuffer 的 Current() 与 ±0 稳定排序](E50030-cub-temporary-storage-and-collectives.md#radix-double-buffer)。 |
| [E50031 FlashAttention 的 head dimension 对应哪个编译特化？](E50031-attention-kernel-specializations.md) | 同时核 QK/V 的维度、SM、前后向、causal/split、dtype 与 FLASHATTENTION_DISABLE 宏。 |
| [E50031 表 · FlashAttention 编译特化](E50031-flashattention-specializations.tsv) | 562 行。从固定源码的调用者、宏、分支和实参区分实例与派发；另列 FlashInfer SM120 NVFP4。 |
| [E50032 FlashInfer 拒绝了 stride、dtype、device 还是 shape？](E50032-tensor-interface-rejection-conditions.md) | shape=(5,4)、stride=(8,1) 区分末轴连续与整张量连续，SM90 FP8 scale 另有独立 dtype/device 门；另见 [NVFP4 自动分配 / 复用 FP4Tensor 与 scale 起始行](E50032-tensor-interface-rejection-conditions.md#nvfp4-output) · [FP32 LSE 预置但不返回](E50032-tensor-interface-rejection-conditions.md#lse-output)。 |
| [E50032 表 · FlashInfer 入口谓词](E50032-flashinfer-guards.tsv) | 500 行。按 routine / 执行分支查谓词，NVFP4 行标明拆包或分配后的内部断言。 |

<a id="results"></a>

## 转换、正确性和性能窗口

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E50021 FP16 中点、溢出、负零和次正规数各舍成什么位型？](E50021-half-conversion-and-rounding.md) | 最近偶数、FTZ、饱和模式分别查。用 1+2⁻¹¹、2⁻²⁴、65520 与 −0 作边界输入。 |
| [E50022 原位输出或返回 None 时，浮点比较器应读哪个缓冲？](E50022-numeric-oracles-and-observable-outputs.md) | 保留调用前快照，核 alias、shape、dtype，再选 atol/rtol、相对 L2 或不匹配比例。 |
| [E50023 SM120 在小 M 下拆 K，会改变哪些计时窗口？](E50023-sm120-serving-and-pipeline-costs.md) | K=8704、split=2。固定模型、并发、graph 和 shape，分别查 kernel、eager、服务耗时。 |
| [E50024 改 tile 或融合后，怎样检验瓶颈是否真的改变？](E50024-kernel-bottlenecks-by-measurement.md) | 固定数值输出和输入，按同一 action 比有效 FLOP、DRAM 字节、eligible warps 与寄存器；另见 [K=4096/8192 的 tile 读流量与 8 行分组](E50024-kernel-bottlenecks-by-measurement.md#raster-l2-bytes)。 |

<a id="timings"></a>

## 同一输入的计时数据

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E50026 逐元素激活在相同 shape 下的向量化需要多少 ms？](E50026-elementwise-vector-timings.md) | LeetCUDA 未披露机型套件。按 variant、dtype、mean_ms 与校验状态筛 elementwise、ELU、GELU、sigmoid 等。 |
| [E50026 表 · 逐元素计时格](E50026-elementwise-vector-timings.tsv) | 584 行。按 operator、variant 和 S/K 查 mean_ms、status、original_check。 |
| [E50027 dot、归一化与 softmax 哪些实现可在同一输入下比较？](E50027-normalization-and-reduction-timings.md) | LeetCUDA 未披露机型套件。在相同 operator、S/K、归约轴、累计 dtype 与输出约定下读 mean_ms。 |
| [E50027 表 · 归约与归一化计时格](E50027-normalization-and-reduction-timings.tsv) | 455 行。以 dot-product、RMSNorm、reduce 等操作筛 shape 与 variant，再核时长和校验状态。 |
| [E50028 矩阵、转置、RoPE、embedding 或 NMS 如何选计时格？](E50028-matrix-and-index-timings.md) | LeetCUDA 未披露机型套件。GEMV/GEMM 按 M/N/K 与 layout 筛选；另见 [NMS 末三项、原索引与含 CPU 时间窗](E50028-matrix-and-index-timings.md#nms-output-indices)。 |
| [E50028 表 · 矩阵与索引计时格](E50028-matrix-and-index-timings.tsv) | 534 行。以 shape、variant 查 GEMV、transpose、embedding 或 NMS 的 mean_ms、status 与 keep。 |
| [E50010 表 · 两设备 KDA decode 48 格](E50010-kda-decode-layout-times.tsv) · [cuLA 许可](cuLA-LICENSE.txt) | 对应 [E50010 H20-3e/GB200 KDA decode 布局对照](E50010-attention-timing-windows.md#kda-decode-fla-layouts)，按 H、N 比较两种 cuLA 状态布局与 FLA（ms/调用）。 |
