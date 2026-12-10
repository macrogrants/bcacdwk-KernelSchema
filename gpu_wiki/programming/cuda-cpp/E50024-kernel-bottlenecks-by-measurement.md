# E50024　从测量选 tile、供数与归约的改动

判断 tile 优化先算该窗口的有效 FLOP、请求字节和可复用数据量，再从同一 action 对照 DRAM 字节、issue、eligible warps、等待、寄存器和 shared。扩大 tile 可提高复用，同时减少并行或增加 register spill；必须观察保持不变的输入与输出。

适用条件为 CUDA C++，卡、版本、指令与测窗按个案注明；区分历史模型与上报。

<a id="contract"></a>

## 输入和验证

例如 GEMM 的有效 FLOP 可按 2MNK×batch，相同输入只改一种 mainloop 或 stage 数，分别测热身后同窗时间和实际资源；按每次采集的 (读+写)/ns 算物理带宽。改变 epilogue 或 precision 则工作和容差也要重定。

<a id="correctness"></a>

## 哪些变更必须重验数值和状态

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| blackwell · epilogue-fusion | 融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核 |
| blackwell · grouped-gemm | 分组 GEMM 的 M 按 expert 变，host 或 device scheduler 用组边界把全局 tile id 还原为 expert 与局部 tile；动态小组和 tail 影响利用率；正确性对照应使用实际 expert 分布 |
| blackwell · software-exp | software exp 通过 range reduction 后用 FMA 多项式近似并重建指数；需与 exp2 参考核误差。SFU 需求、数据类型及负载决定原 B200/B300 可比性 |
| generic · gpu-memory-hierarchy | 从 workload 的读写字节、访问方向与 tile 重用估算候选优化，再按 reference 校验输出；整模型的效益仍需原服务范围 |

<a id="detail-3"></a>

分组 GEMM 要逐组检查有效行与 padding 的写回边界。软件 exp 则用同样输入比较舍入后的输出，另核特殊值和每段近似误差。

<a id="memory"></a>

## 访存或布局改动何时会反而变慢

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| b200 · cutlass-python-blackwell-gemm-peak-performance | 原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本 |
| b200 · flash-attention-4-blackwell-hardware-imbalance | attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；记录各架构的 warp 分工及累加器位置。比较算法用相同的 Q/KV 序列长、head 数与 head 维度、dtype、mask 和计时窗口 |
| b200 · nvfp4-gemv | GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape |
| blackwell · compute-bound | 将 TMA readiness、tensor issue、非 MMA 工作及 stage 循环分离；sectors、等待和 active-cycle 指标要带原分母与真实工作负载 |
| blackwell · cuda-cpp | 把 TMA 每 stage 的预期字节与 arrive 对齐；CTA 中的单发起者发 MMA，alloc/dealloc 则需要规范指定的全 warp 参与 |
| blackwell · cute-dsl | Hopper 的 TMA/WGMMA 与 Blackwell 的 TMA/UMMA/TMEM epilogue 分工不同；哪个 warp 发起，哪个 warp 等待和回写，依具体 schedule |
| blackwell · cute-dsl | 按 1/2SM atom 及 A/B 存储位置实例化 tiled MMA。TMA copy 附带 descriptor 和坐标，不可把普通线性偏移当坐标张量 |
| blackwell · deepgemm | DeepGEMM 的 Hopper 路径与 SM100 路径在 scale 打包、WGMMA/tcgen05 与 promotion 上不同；该版本 README 要求对 scale 做 TMA 对齐与相应转置 |
| blackwell · flash-attention-4 | FA4 让 MMA 与 softmax/epilogue 重叠；阶段工作量、TMEM 周转及 tile 交接依固定 kernel 的调度 |
| blackwell · flash-attention-4-warp-specialization-2cta | attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；记录各架构的 warp 分工及累加器位置。比较算法用相同的 Q/KV 序列长、head 数与 head 维度、dtype、mask 和计时窗口 |
| blackwell · flashmla | MLA 按 dense/sparse、prefill/decode 及 KV 压缩格式选路径。作者例的 FP8 token cache 另含 scale 与位置编码，不能当一块连续 BF16 的 K/V |
| blackwell · memory-bound | GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape |
| blackwell · nvfp4-gemm | 原稿的 128 B TMA 对齐过宽。tensor map 对齐按实际 API 的地址、stride、interleave、swizzle 字段；示例 89 的 A/B 类型对齐为 16 B |
| blackwell · ping-pong-scheduling | 两个工作组交错 MMA 与 epilogue/访存；只有前一份结果完成且下一块可领时才能重叠 |
| blackwell · swizzling | swizzle 要同时符合 TMA descriptor、SMEM tile 布局与 consumer 的地址约定。历史“Blackwell 一律 128 B”按具体 opcode、形状和 swizzle 修正 |
| blackwell · two-cta-cooperation | 两 CTA 组成配对组，同一 MMA group/资源释放需按两边 warp 的参与合同核；TMA 复制的去向另由 cluster mask 指定 |
| blackwell-geforce · nvfp4-split-k-gemv-pitfalls | 原 NVFP4 循环每步处理两个 m16n8k64，各 K 分片必须整除 128；挑 split 数时先核 K/S |
| blackwell-geforce · nvfp4-split-k-gemv-pitfalls | 档案中这版二进制直接读 CUTLASS-swizzled SF_B；沿用旧 scale 转换可错，即便 packed B 本身未变 |
| blackwell-geforce · sm120-nvfp4-decode-gemm-production-pitfalls | 加深 cold-weight GEMV 的预取会增加每 CTA 共享内存。若驻留块减少，单 warp 的延迟收益可被总并发请求数下降抵消 |
| blackwell-geforce · sm120-nvfp4-decode-gemm-production-pitfalls | 该例冲突发生在给 MMA 输出端口喂 scale 的标量 LDS；单改 padding/swizzle 可能破坏对齐与 copy layout，应核最终 scalar load |
| blackwell-geforce · sm120-rmsnorm-mlp-pdl-pitfalls | 缩小 row chunk 会重复 GEMM 启动与 scheduler 设置；等待未就绪 chunk 的 CTA 还占驻留资源，cache 标志只省部分轮询 |
| generic · flash-attention-1-to-4-gpu-evolution | attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；记录各架构的 warp 分工及累加器位置。比较算法用相同的 Q/KV 序列长、head 数与 head 维度、dtype、mask 和计时窗口 |
| generic · hierarchical-reduction-memory-bound | 行归约按 lane/warp/block 分层合并，行长、连续维与最后一次 store 决定加载宽度和 shared 临时空间 |
| generic · smem-swizzling-bank-conflicts | shared swizzle 减少给定 lane-to-bank 映射冲突；CTA raster 改变 L2 tile 重用。两者作用层级不同 |
| generic · thread-block-cluster | 使用 cluster launch 后 CTA 才能按 rank 访问 peer shared memory；读取前和 peer 退出前分别保证访问已经安全 |
| generic · warp-specialization-design-principles | SM90 中可由不同 warpgroup 负责 TMA 与 WGMMA，交接依赖 mbarrier 与组等待。与 SM100 的单发起者 MMA 分开 |
| hopper · cluster-level-reduction | 使用 cluster launch 后 CTA 才能按 rank 访问 peer shared memory；读取前和 peer 退出前分别保证访问已经安全 |
| hopper · hopper-optimization-insights | SM90 侧 TMA 与 WGMMA 的生产消费要分别核 transaction、warpgroup commit/wait 和最后一次 output store |
| hopper · seesaw-warpgroup-scheduling | Hopper persistent/Seesaw 用两组错开 QK、softmax 和 PV 以填补 pipeline 空隙；具体有效性依寄存器、原 KV shape 与 warmup |
| hopper · tma-tensor-memory-accelerator | TMA load 的主机 descriptor 限定形状与 strides。epilogue 的 shared→global store 使用单独的提交/完成协议，重用源 buffer 前要等待 |
| hopper · warp-specialization | SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色 |

<a id="scheduling"></a>

## 哪些工作可以重叠，哪些必须等

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| blackwell · chunk-parallelism | 切分工作提升并行度但引入中间状态与合并。调 tile 前先查相邻 lane 的地址和 transaction，按原逻辑字节核带宽 |
| blackwell · nvfp4-gemm | 原 SM100 NVFP4 使用 ptr-array warp-specialized schedule，stage 中分别存 A/B 与 SFA/SFB；SM103 的输入和运行检查回各自 collective |
| blackwell · pipeline-stages | 多级共享环用 stage index 与 parity 回收；增 stage 增加每 CTA 占用，必须给尾轮 drain 留出正确的 full/empty 状态 |
| blackwell · programmatic-dependent-launch | PDL 是 producer/consumer kernel 间依赖的启动机制；在消费区域前放置设备端依赖等待 |
| blackwell · tensor-core-volta-to-blackwell | WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核 |
| blackwell-geforce · nvfp4-split-k-gemv-pitfalls | Split-K 按 K 分片并合并 partial；Stream-K 调度同样可能担负 partial 协调，叠加时核额外流量与同步 |
| generic · async-global-to-shared-copy | 异步 global→shared 可省中转寄存器，双缓冲消费前仍须等待对应 group 并同步参与线程 |
| generic · gpu-architecture-deep-dive | CTA grid 映射到物理 SM 由设备调度，warp 内 divergent path 及 block 资源影响可用并发；每 SM 的资源上限须按实际设备取值 |
| generic · gpu-execution-model | CTA grid 映射到物理 SM 由设备调度，warp 内 divergent path 及 block 资源影响可用并发；每 SM 的资源上限须按实际设备取值 |
| generic · gpu-instruction-optimization | WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核 |
| generic · register-pressure-warp-occupancy | 每块的寄存器、共享 stage 与最大驻留 CTA 共同限制 occupancy；调整 stage 深度后查 ptxas 资源与真实 launch |
| hopper · dsm-crossover-fp8-dequant | 原 H800 FP8 MLA 的 DSM crossover 让两 CTA 各自解量化一部分 token，再把半块供 peer 消费；多出的同步与单 CTA 版本分开比较 |

<a id="detail-6"></a>

TMA 发出后可以处理另一个已就绪 stage；消费当前 stage 之前，该 phase 仍要满足预期字节与到达条件。

<a id="implementation"></a>

## 选实现时先核哪个接口或目标

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| b200 · gdn-decode-kernel-no-tensor-core | 单 token GDN decode 与成块 prefill 的状态依赖和有效矩阵规模不同。分开核 tile 并验证最终 state |
| blackwell · cute-dsl | TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列 |
| blackwell · fused-moe | 两个 expert projection 共享输入 X，可同时计算 gate、up 后做 activation×up；输入 tile 复用须保住两组 accumulator、路由与输出的对应关系 |
| blackwell · gated-delta-net | Gated DeltaNet 用上一个 token 状态更新当前状态；chunk prefill 可把块内工作变为矩阵运算，decode 仍要返回正确最终状态 |
| blackwell · low-sm-utilization | CLC worker 先执行自己的 work tile，再处理被取消的未启动 cluster；终止由 cancel 结果决定。MoE 不均衡和末波会改变可节省的空闲 |
| blackwell · nsa | NSA 的压缩、选择和局部 sliding-window 是不同的数据通路；块选取引入 metadata 和合并代价，论文速度只归原模型与输入 |
| blackwell · nvidia-cuda-toolkit-blackwell-support | toolkit、CUTLASS release、PTX ISA 与目标 arch 各有独立门禁；编译/运行以对应版本同一模块为准 |
| blackwell · qwen3.5-gdn-prefill-kernel-optimization | 单 token GDN decode 与成块 prefill 的状态依赖和有效矩阵规模不同。分开核 tile 并验证最终 state |
| blackwell · tail-effect | 最后一波 tile 数不满可产生 SM 空闲。修改 raster、grouping 或细分 K 同时会改变 L2 重用、reduce 和调度开销 |
| blackwell · tma-gather-sparse-decode | 原 sparse decode 遇到离散 KV token，gather4 合并四个坐标。性能表区分原卡与工作负载；实际合法的坐标、完成机制见对应 PTX |
| blackwell · wgmma-to-tcgen05 | 从 WGMMA 迁移至 tcgen05 需把 D 改用 TMEM 并重做读回和 group 完成协议。swizzle、单次 M/N/K 必须按 descriptor 与 variant 核，无统一 128 B 规则 |
| blackwell-geforce · nvfp4-split-k-gemv-pitfalls | C1 外面新包 custom op 会改变图节点和编译边界。即使内部仍调 CUTLASS，也需复查逐 prompt 输出 |
| blackwell-geforce · nvfp4-split-k-gemv-pitfalls | CUDA Graph 下对比相同服务配置、prompt 正确性和两种顺序的 TPOT；冷算子、中间 fallback 或历史基线的胜负不能替代这项检验 |
| blackwell-geforce · nvfp4-split-k-gemv-pitfalls | SM120 小 M 的 split-K 先看 N 方向 CTA 数；N 已提供足量 tile 时，拆 K 只增 partial workspace、二次 reduce 与依赖边 |
| blackwell-geforce · nvfp4-split-k-gemv-pitfalls | 把 split-K partial workspace 的申请移出 graph capture/replay 热段，并按存活期复用 |
| blackwell-geforce · sm120-nvfp4-decode-gemm-production-pitfalls | 历史 b12x tactic 对 M bucket 敏感；仅按 N/K 的 dispatch 无法保证 symbolic M 的其余桶适用 |
| blackwell-geforce · sm120-rmsnorm-mlp-pdl-fusion-report | 原 SM120 NVFP4 decode 与 RMSNorm/MLP 比较将 split-K、workspace 或 PDL 的组件计时再接同配置 graph replay、prompt 精度和服务延迟。逐失败条件见 91–114 |
| blackwell-geforce · sm120-rmsnorm-mlp-pdl-pitfalls | PDL 可提前启动消费者。读 input_fp4/input_sf 前需等生产完成；只有整 A 一个信号时，可消费的粒度也是整 A |
| blackwell-geforce · sm120-rmsnorm-mlp-pdl-pitfalls | 该 fused/PDL 试验的 kernel、component 与端到端 TTFT 使用不同窗口；次序翻转或较差的组件路径都须单独保留 |
| generic · flashinfer-efficient-attention-engine | FlashInfer 的 JIT 生成/外部 cubin 加载是不同后端；记录 target、数据布局、最终选择函数及缓存的模块版本 |
| generic · l2-cache-persistence | stream 的 L2 access policy window 区分 reuse 与 streaming；命中比例和窗口字节受实际 set-aside 与竞争限制 |
| hopper · split-kv-tile-scheduler | Split-KV 先按 KV 段产生 partial_O 与 log-sum-exp，再按每段归一化权重合并。分得太细会增 combine |

<a id="detail-8"></a>

## 如何用真实调用核历史 PDL 示意

旧笔记把 PDL 描述成 Blackwell 专用，又以内核端直接调用 Python 方法表示依赖。FlashInfer 的实际支持函数检查 CUDA 设备并接受 major≥9，LayerNorm 的宿主 launch 接收 use_pdl，消费者等到上游到达相应依赖点才开始读数据。GQA 的触发位置又在最后输出 store 之前。每种 kernel 的内存可见性、触发与等待须回到该版完整协议。[PDL 触发与等待](../cute-dsl/E70003-async-copy-and-pipeline-completion.md)

<a id="detail-9"></a>

## Mojo 四篇用了哪个比较口径

这组 B200 教程以朴素矩阵乘为起点，依次引入硬件指令、流水、调度。其 cuBLAS 对照随问题形状而变。

<a id="detail-10"></a>

## Llama 8B 的 83% 怎样换算端到端收益

若这些 kernel 的吞吐提高 10%，其余时间固定，则总加速为 1/(0.17+0.83/1.1)≈1.082。若“10%”指缩短耗时，则是 1/(1−0.83×0.1)≈1.091。原始 trace、批量及采样窗没有随该行提供。

<a id="detail-11"></a>

## 从 cp.async 到 WGMMA、UMMA，数据何时可消费

Ampere 的 global→shared 可以用 cp.async 分组并等待；它只处理拷贝。Hopper 的 TMA 与异步 WGMMA 可分别发起，WGMMA 累加器在寄存器，持久 CTA 可在一个 kernel 中处理多个 tile。此 SM100 路径让 MMA 写 TMEM，输入 tile n+1、计算 n、写出 n−1 可以在独立缓冲和完成条件齐全时重叠。写回需要经过适用的 TMEM load 与目标存储。

<a id="detail-12"></a>

## 4 行基线的累加和写回在哪种精度

两个网格维度选择 row/col，并检查 row<M、col<N。各线程把 BF16 输入转换到 FP32，在 K 上累加后一次舍入为 BF16。BF16 的 8 位指数、7 位显式尾数，其最大有限值约 3.39×10³⁸；FP16 则为 65504。

<a id="detail-13"></a>

## 4096³ 计算中两块 BF16 输入 tile 要多少共享内存

该示例 A、B 的 tile 均为 64×64，每元素 2 字节，一对输入占 16 KiB。K=4096 时需 64 个 K tile；保留部分和，到末轮才写最终 C。系列从约 5 到约 293 TFLOP/s 的值是作者记载，不能由 16 KiB 算出。旧表以约 228 KB 作该例可用空间的比较，实际单块 shared opt-in 和每 SM 容量应分开查询。

<a id="detail-14"></a>

## TMA 的单发起者何时可交出一块 BF16 输入

tensor map 为数据地址、维度与步长等提供描述。该例选一个线程发拷贝，对目标 barrier 登记预期字节。该 phase 的到达与传输字节条件都满足后，消费者才读取。8×16 B 的 core matrix 对 BF16 是 8×8 个值；文中 64×64 例按 64×8 子块描述八次，相邻形状须重算。

<a id="detail-15"></a>

## MMA 指令描述、SMEM 描述与 TMEM 地址分别指什么

教程单 CTA 例到 128×256×16，双 CTA 例到 256×256×16。32 位 idesc 编码该指令的类型、转置和形状等。每次 K 切片的输入描述携带共享地址及布局，例中 leading/stride 两种字节偏移分别给出 64×16=1024 B 和 8×16=128 B。TMEM 每 SM 128 行×512 列×4 B=256 KiB，最小分配 32 列。写出例将 16×256b load 的线程片段分配给输出 tile，256 bit 等于 8 个 FP32；SMEM 中存的是 tile、barrier 和分配返回的地址槽。

<a id="detail-16"></a>

## 同一 B200 教程的 155.0、288.3、293.6 怎样复算

作者对 4096³ 依次给 155.0、288.3、293.6 TFLOP/s。后两者逐阶段变化约 +86.0% 和 +1.84%。原文另写“0.7% slower”，与 293.6/288.3 的方向不一致，原 NCU 报告与逐次采样均未随该段提供。仅凭计算和访存利用率均低，无法独立断定达到 DRAM 带宽上限。

<a id="detail-17"></a>

## 128 B swizzle 如何改变同一 8 行的 bank 映射

以字节地址和 32 个 4 B bank 为单位。Swizzle<3,4,3> 用地址位 7–9 异或位 4–6，最低 4 位保留；分组单位 16 B，可容 8 个 BF16。原未变换的 128 B 行跨距让相邻行回到相同 bank 组。实际冲突还取决于同一次事务请求的地址；对同一字的广播需另看。

<a id="detail-18"></a>

## SMEM→GMEM 用 TMA store 前后各等什么

例中先将 TMEM 的 FP32 读入寄存器，转成 BF16，stmatrix 按 swizzle 写回 SMEM。通过异步代理栅栏使写入可见，再发起 S2G TMA，以 commit_group/wait_group 跟踪该组写出。BN=128 的教程配置由两个发起者提交两次 store；它与 TMA load 的 transaction barrier 有不同的完成协议。此前每线程 4 B 的写法只代表该示例。

<a id="detail-19"></a>

## 2×2 多播与一条 2-CTA MMA 各省掉哪项传输

2×2 的例中同一行共享 A、同一列共享 B，16 位 mask 标识接收 CTA，减少重复的 global→shared 请求。cta_group::2 则让一对 CTA 用各自的半块 B 参与同一次运算，leader 发出指令，完成通知按对应 multicast mask 投递。示例 M=128 或 256，M=256 时配对覆盖两半累加器；实际运行不能从多播掩码推定。整个第三篇的 85% 属加入输出双缓冲后的末项，不应标到仅多播那步。

<a id="detail-20"></a>

## 双 CTA 五级循环缓冲与 warp 分工有何代价

该示例在 256×256×16 BF16 配置列 A、B 各 16 KiB，C 占 64 KiB，以五级环形 AB 缓冲错开 TMA/MMA。一个 warp 发 TMA，一个发 MMA，四个处理输出，不同 full/empty 或 compute barrier 保护交接。该教程的记录为 360.2→1429 TFLOP/s，并以自身 cuBLAS 计约 20%→81%；没有原 profile 可独立验证瓶颈归因。旧段另写 227 KB 可用 shared 与末段 15% 差距；后一个比例的分母是作者 cuBLAS 对照，并非 GPU 理论峰值。

<a id="detail-21"></a>

## 输出双缓冲为什么能省出 48 KiB

不保存整个 64 KiB 输出 tile，改用两个 StageN=32 的子缓冲；该示例两者合计 16 KiB。首轮用空缓冲，后续可用 wait_group[1] 保留至多一组在飞，退出前等全部 store 完成。作者记约 +64 TFLOP/s、约达对照的 85%，没有提供逐次测量。64−16=48 KiB 可重新分给输入，原文另以约 40% 描述其早期 shared 占用，缺同一实例的完整动态字节清单。

<a id="detail-22"></a>

## 静态持久调度怎样改成 Blackwell CLC

静态例启动约 SM 数量的 CTA，按 grid 步长处理后续 tile。资源被其他流占用时，各 CTA 分配的工作可失衡。CLC 例按完整问题启动，由调度 warp 请求取消尚未启动的 CTA 或 cluster，成功才取得后继坐标；失败时结束取任务。每个响应槽 16 字节，两个槽用 empty/full mbar 交接，提前取下一坐标让 TMA 准备与当前写 C 重叠。

<a id="detail-23"></a>

## 交替占用 TMEM 列怎样改变写后读依赖

MMA_N=256 的例让 epilogue 从一半列读旧累加器，MMA 写另一半，0–255 与 256–511 交换角色。accum_full 和 accum_empty 防止读方尚未结束就覆盖。教程中“epilogue 写列”的文字与前述 TMEM→SMEM 读方角色矛盾，应按数据方向辨认。

<a id="detail-24"></a>

## 512×8192×5376 与 4096³ 应选同一个 N tile 吗

例取 M=512、每 CTA 对应 128 行。N tile 为 256 时 4×32=128 个 CTA，为 224 时 4×ceil(8192/224)=148 个 CTA，最后 128 列有效，尾部需 predication。与教程所用 148 SM 数相等仅说明覆盖。作者提 Gemma 3 27B、kbench 和最高 +6%，未给原服务 trace、比较对象版本与采样窗口。这里 M 可由 batch×prompt length 形成。

<a id="detail-25"></a>

## Python 编译时间、算子时间与采用量如何分开

旧 GTC 综述归于 B200 的 8K³ 示例，宣称编译速度超过 100×，并提到单日下载 20 万、累计 560 万及若干采用方。冷编译应对同版本和缓存状态计时，暖启动还需区分宿主调用、设备运行与同步；该综述段没有原编译日志、下载统计窗口或逐次性能记录。语言评价与课程目录只作为来源索引。GTC 2026 综述给出的每篇约 200–300 行属于课程规模；下载、编译速度各用不同分母。

<a id="detail-26"></a>

## 逻辑输出 tile 如何变成 MMA 的实际输入

CuTe 的 atom 给指令和线程/值分布，tiled copy/MMA 扩展分片，collective 安排 TMA、MMA、流水及 epilogue，device 层提交 dense/grouped 问题。A 沿 M/K、B 沿 N/K 取 tile，partition_A/B 与 tma_partition 分别建立 MMA、拷贝视图。该 SM100 示例中 SS 的 A/B fragment 是 SMEM 描述，累加器在 TMEM。K tile 数决定迭代次数，ab_stages 是 SMEM 缓冲个数。相邻输出可复用同一行 A 或列 B。

<a id="detail-27"></a>

## 一级 MMA 时间怎样估算四级流水可遮蔽的延迟

旧 B200 FP16 配置 128×256×64、ab_stages=4，以 TMEM→RMEM→GMEM 写出，随机输入报 1.64 PFLOP/s。教程以每 stage 512 cycles 估 (4−1)×512=1536 cycles，低于给出的约 1800 cycles，另报 wave 内约 72%。这是填充后的模型；group 等待、空/满 barrier、SMEM 容量及变频会影响结果。原卡采样与 NCU 报告未随该段提供。十进制换算 1.64 PFLOP/s=1640 TFLOP/s。

<a id="detail-28"></a>

## 2CTA 后什么时候七级 AB 流水有余量

例中沿 M 配对，2×1 cluster 得 1 对，4×4 得 8 对；leader 提交一条 CTA-group MMA。B 在 pair 中共享，减少每 CTA 的 B 存储，腾出的空间使该配置能取七级，(7−1)×512=3072 cycles。该 2CTA 示例的 M=256；3072 cycles 与该教程所估约 1800 cycles 比较。

<a id="detail-29"></a>

## 减小 K 后，为什么 epilogue 的收益比例会变

示例取四个输出 warp，加一个 MMA warp 和一个 TMA warp，共 192 线程。将输出按子 tile 经 TMEM→寄存器→SMEM→TMA S2G 写回，缩短或隐藏写出阶段。来源给 2K/4K/8K/16K 的方阵依次 1.18/1.11/1.03/1.00×；相同 M、N 但 K 固定 256 时给 1.51/1.51/1.53/1.57×。第二组不能按立方计算 FLOPs。

<a id="detail-30"></a>

## 持久 CTA 在哪一个 tile 间能省 prologue

同一 CTA 领取下一输出 tile 后，前一 tile 的 epilogue 可与下一 tile MMA 重叠。相对每波重新起步的模型，最多消除 num_waves−1 次中间启停；首段填充和末段排空仍在。来源的小 K=256 窗给 M=N=4K、8K、16K 三点 1.51、1.74、1.84×。

<a id="detail-31"></a>

## preferred 与 fallback cluster 为什么要同时准备

大 cluster 促进 TMA multicast 与相邻 tile 复用，小 cluster 可填资源量化的空隙；例如四 CTA 为一组、18 个可用槽只能先排 16 个。B200 教程给 8K³ L2 hit 46.17%→73.63%，16K³ 32.89%→51.13%，对应 1.09×、1.26×，后者约 1597 TFLOP/s。

<a id="detail-32"></a>

## CLC 在有竞争的流中能领哪块工作

请求针对尚未启动的工作，返回成功才消费所得坐标。教程让背景 kernel 占 20 个 SM，报告 4K³、8K³、16K³ 为 1.36/1.29/1.34×。运行时的资源竞争是这组数据的条件；该测量没有公开原始样本。

<a id="detail-33"></a>

## 解量化后接 GEMM，后继在哪一行等

主 kernel 在可提前启动的点 trigger；后继可以先做独立 prologue，再在第一项依赖激活值的读前 wait，launch 端设置 use_pdl。来源给 256×16K，K=64、128、256、512 时 1.12/1.16/1.13/1.10×，对应整个 Dequant+GEMM 窗。

<a id="reuse"></a>

## 复用与算术强度由哪些字节决定

先算该 tile 的有效输入/输出和中间量，再和同工况 DRAM 字节对照。fusion 或 recompute 可能省掉写回、增加算术或寄存器压力。原窗口缺流量时只列可检验的假设。

<a id="precision"></a>

## 改变指令精度后怎样验算

分别固定 A/B/scale 编码、累加和输出转换。packed SIMD 须对每个 lane 的值与 NaN/舍入条件校验；把普通或整数 MMA 的支持搬到另一矩阵形状前先查实参。

<a id="detail-36"></a>

SFU 项的原 unit 为空；来源描述中实测接近饱和的 15.84/cycle/SM 取整为 16。字段路径含 subpartition，并没有改变实验的每 SM 分母。[SFU 的 15.84/cyc/SM 如何舍入](../../microbench/nvidia/b300/tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#sfu-throughput)

<a id="detail-37"></a>

## 为什么向量宽度和命中率都不足以定结论

核每 lane 地址、跨行对齐、有效掩码、cache selector 与工作集。shared bank conflict 要在实际访存宽度和 bank 映射上解释；缓存比率使用同一请求子集的分母。

<a id="pipeline"></a>

## 增加 stage 或并发度该检查哪项

明确生产者提交、消费者等待与每 stage 在途数据。MLP、软件 pipeline 和 warp specialization 采用不同并行度；比较前固定问题规模、可占用 CTA、同步频率及计时窗。

<a id="parallelism"></a>

## 怎么区分尾波、负载不均和指令依赖

把 tile 数、grid、实际驻留与每组有效任务配起来。小网格可能设计来测部分 SM。分支发散、ILP、持久队列和波次量化需分别用相应实测验证。

<a id="diagnostic-selection"></a>

## 原子库的映射能回答哪个问题

方法映射将症状连到候选技术、探针和待验证的量。例如研究 L1 carveout 时要显式设档并扫工作集，按每档实际有效容量解释。映射、代码中的回退周期和真实运行返回各自注明。

<a id="transfer-or-reuse"></a>

## 搬运和重新分配占主导时，先改数据流的哪一段

让连续 kernel 共享留在 GPU 上的中间张量，避免来回经过主机。小传输可按同一依赖批量提交；用 pinned host buffer 和独立 stream 时，确认 copy 与计算确有重叠，再以 pipeline 完成时间比较。反复分配与释放可先改复用缓冲、内存池或按 stream 排序的分配。多路 CPU 主机上，固定 CPU/内存 NUMA 节点并核对 GPU 所在 PCIe 根，再复测传输吞吐。

<a id="reduction-fusion-hierarchy"></a>

## 归约和融合各能省去哪些访问

分块计算时，每 CTA 负责输出 tile，协作将输入搬到 shared 并重复消费，最后写回输出；选 tile 时同时核可合并访存和片上空间。归约先在单线程局部累加，再以 warp shuffle 合并 lane，跨 warp 走 shared 暂存及对应同步，跨 CTA 可另发归约 kernel 或用该算法允许的 atomic。融合可把中间结果留在寄存器或 shared，从而减少 launch 和临时全局读写；应同时核资源及真实整段时长。

<a id="output-and-async-errors"></a>

## 数值偏差与启动失败如何区分

记录实际计算、累加、写回 dtype，用独立参考与相应容差检查。FMA 与归约重排会改变浮点舍入，FP16/BF16 的量化会引入另一个误差源。为每个运行时 API 核返回状态；launch 后核即时配置错误，再在刻意选择的同步点检查延迟报告的异步执行错误。

<a id="detail-44"></a>

## 两次 __syncthreads 与 T 倍减少读量各依赖什么

H=W=K=64、CTA 方形输出 tile=16，朴素每输出逐 K 从全局读 A 和 B，一共 524288 个元素；每 CTA 每 K tile 各读一个 16×16 的 A、B，共 32768 个，另有 4096 个输出写。两个同步分别防止消费未装齐的数据、下一块覆盖仍在消费的数据。此处算源码显式读取；缓存、边界及双缓冲会影响实际 DRAM 和同步协议。

<a id="application-scale"></a>

## 并行比例相同时，为什么两种加速上界不同

固定工作量下 Amdahl 加速为 1/[(1−P)+P/N]；P=0.9、N=10 得约 5.26，N 趋于无穷也只到 10。若同一比例是扩规模作业中的并行份额，Gustafson 的 N−(1−P)(N−1) 给 9.1。必须先说清固定工作量还是固定运行时间。

<a id="application-copy-and-allocation"></a>

## 传输、分配与 NUMA 怎样进入端到端模型

多次往返时保留中间数据在 GPU，比较原 CPU 执行节省与跨总线复制加同步代价。旧表对 PCIe Gen3/4/5 x16 给约 16/32/64 GB/s，GPU 互联给 50–900 GB/s 的跨度：使用时需设备、代际、方向及单向/双向口径，并用本部署链路验证。批量传输可摊销固定费用，pinned host memory 能配合异步 DMA；原泛化的 2–3× 没有同窗不能移植。预分配/内存池、stream-ordered 生命周期与多 socket 的 NUMA/PCIe 亲和同时影响墙钟时间。

<a id="application-operator-patterns"></a>

## 怎样区分 tiling、分级归约和融合的收益

一个 CTA 对一个输出 tile，先合并装入 shared，再复用数据后写输出；原操作不需要的 global 往返才是理论节省。归约依次在每线程、warp shuffle、shared 跨 warp、全 grid 原子或多 pass 合并。融合省 launch 或中间写回，却可能增加寄存器、shared 与依赖；以相同最终输出、精度和时间窗复核。

<a id="application-deploy"></a>

## 上线时哪些验证依赖实际目标与异步错误

用数值参考核完整输出及容差，FP16/BF16、FMA、归约次序会影响舍入。launch 后的提交错误和之后才暴露的设备错误应分别读取。发布原目标的 cubin 并保留合适虚拟架构 PTX，可为后续 JIT 留路径；并非任意跨架构 PTX/驱动组合都能工作。计算模式决定进程共享/独占能力，需部署侧真实配置信息。

<a id="simt-coordinates"></a>

## 线程、warp、CTA 与 grid 的索引能否直接当作性能

CUDA 线性线程可取 blockIdx.x×blockDim.x+threadIdx.x；二维 row/col 分别用 y/x 维。CUDA warp 为 32 lanes，多个 warp 组成 CTA，多个 CTA 组成 launch grid。多维形状本身只是坐标组织，但 x 最快变化，所以改变 blockDim 会改变每 warp 实际地址。AMD wave 宽度要查具体架构/模式，不能把 64 推给所有 AMD。

<a id="simt-branches"></a>

## 怎样区分 warp 内分歧、整 warp 选路与 predication

threadIdx.x%2 将相邻 lane 分到不同路径；(threadIdx.x/32)%2 按整个典型 CUDA warp 选路，仍需核实际 block 与活跃 mask。短分支可被 predication 降低控制开销，但被谓词屏蔽的结果与可合法访问的地址不同，不能声称所有 lane 安全执行两次访存。

<a id="simt-latency"></a>

## “800 cycles 除以 32 等于 25 个 warp”是否成立

按 Little 定律，所需在途工作=延迟×目标发射率，但单位必须相同。若 800 cycles × 1 条 warp 指令/cycle，则需 800 条在途 warp 指令；只有发射率按 lane 操作计量且每条都覆盖 32 个有效 lane 时，才能用 32 做相应的单位变换。每 warp 能维持几条独立指令、scoreboard 及有效 warp 数均需另证。

<a id="simt-concurrency"></a>

## 不同 stream 的 kernel 何时能重叠

同一 stream 内有顺序，不同 stream 在无依赖且资源允许时可重叠。legacy 默认 stream 与 per-thread 默认 stream 的隐式同步规则不同，不能一概判断。上下文、硬件资源与调度也会限制并发。多个 context 可能有切换/时间片代价；用同一上下文的独立 streams 时仍应从时间线核实。

<a id="instruction-arithmetic"></a>

## 更换数学函数、FMA 或整数除法时，怎样保住数值合同

float x×3.14 和 x×3.14f 的字面量精度不同；先核生成代码。fast sin/cos/exp/log/pow/rsqrt 可能交换精度、特殊值或舍入；某些消费卡 FP64 峰值仅约 FP32 的 1/32 或 1/64，不能推广到其他卡。FMA 单次舍入、计 2 FLOP，不表示所有代码自动快两倍。无符号除以 2^k 可右移、取模可掩码，带符号负数需比较截断/算术右移规则。常数除法可能由编译器展开，动态除数需在同目标 SASS 核是否真的昂贵。

<a id="instruction-control"></a>

## 何时不能用乘零去掉分支

把分支改为 flag×expensive_compute(x)，未选路径仍会算；其副作用、非法地址、NaN×0 都可能破坏结果。仅在成本、异常值与写回合同允许时才适合，按 warp 排输入也能减少分歧。对 4 次 dot 循环可展开减少回边和提供 ILP；过度展开会加长活区、增寄存器和指令缓存压力。

<a id="instruction-attribution"></a>

## 算术强度怎样同单卡带宽和峰值比较

AI=有效 FLOP/实际约定的字节，转折点=同卡同精度峰值 FLOP/s ÷ 带宽 B/s。AI 低于该值只说明理想模型是带宽受限；需同窗采集 DRAM/L2/warp 活动和实际执行指令才能归因。旧表的 occupancy >50% 或 SM 活动接近 100% 是调研经验，不是可以跳过正确性与独立 wall 的门禁。

<a id="legacy-gemm-scope"></a>

## 如何阅读社区 GEMM 的优化阶梯

缺每次具体库算法、时钟、布局、warmup/计时与允许再发布的报告，不能用这些数补某张卡的测量表。

<a id="legacy-gemm-flops"></a>

## 朴素 NN GEMM 的工作和 warp 地址怎样核

C=A×B 对 M×N×K 约计 2MNK FLOP；计时秒和同精度基线决定 TFLOP/s 及百分比。逐输出元素的点积重复读 A/B，固定 k 时让相邻 lane 沿 B 的连续列读取，C 输出也沿连续列写。原教材用 4092² 形状、若干卡的理论峰值和社区跑分作为线索；同一代码在改变布局/对齐、转置或库默认 TF32 后数值和分母都会变，缺报告不引用旧倍数。

<a id="legacy-gemm-shared"></a>

## tile 能使显式的 A/B 读多少次

对输出 tile BM×BN 和一段 BK，A/B 有 BM×BK、BK×BN 个元素，乘加 2×BM×BN×BK 次，故暂忽略 C/scale 时 AI≈2BM BN/[b(BM+BN)]（b 为每元素字节）。64³、16×16 目标示例的朴素全局元素读 524,288，按 CTA 复用为 32,768，另写 4,096 个 C。边缘 tile、缓存和实际 DRAM 要另测。两道屏障分别保护装入后消费与下一轮复用。

<a id="legacy-gemm-register"></a>

## 每线程生成 TM×TN 个输出时资源怎样增长

线程将一段 A 的 TM 项与 B 的 TN 项作外积，可积累 TM×TN 个输出。增 TM/TN 提高每次加载的再用次数，也线性/乘积增加操作数和 accumulator 活区。warp tile 决定 lane 间分工，CTA tile 决定数据共享；分开计算每 warp 寄存器、shared 双缓冲、block 中线程和尾波，核 ptxas 资源与真实吞吐。

<a id="legacy-gemm-matrix-core"></a>

## WMMA/MMA 的 tile、类型和写回合同怎样对齐

先选目标支持的输入、累加器和 M/N/K atom，再确定 lane fragment 的实际布局。WMMA 接口使用 warp 参与，内联 mma.sync 需精确寄存器组和类型，不能把任意矩阵指针当作合法 fragment。以 FP16 输入/FP32 累加时，基线 cuBLAS 必须选择同样数学模式，尾部不足 tile 的元素须安全 predication/padding；该版本的多个版本排行不是共同工况。

<a id="legacy-gemm-split"></a>

## 何时用 split-K 或 Stream-K

9 个等时 CTA 在四个可用槽需要 3 波，槽利用率 9/12；它与矩阵边缘填满几何 tile 的有效输出比例是两件事。当 M/N 网格不足时 split-K 将 K 段并行，增加 partial 工作区、原子或第二次归约；Stream-K 则按累积 K 工作量分配和协调边缘 tile。GEMV 的 M=1 常受权重流量限制，向量访问、多独立装载或双流水需等同精度/边界输入复测。

<a id="legacy-gemm-choice"></a>

## 怎样选 BM/BN/BK 和比较库实现

算法用途先定精度、布局、常规/skinny shape 和 epilogue。较大的 BM/BN 提高复用，过大的 tile 可能让网格、寄存器或 shared 限制主导；BK 增加一轮 stage 内 K 工作与容量，不应凭 tile 总元素判并行度。不同 cuBLAS autotune、GPU/时钟功率、边界与精度可能改变赢家；社区跨平台对照只保留有限来源与原比较口径，代码或单个峰值不构成固定保证。

<a id="operator-cases-reduce"></a>

## reduce 的同形状比较需对齐哪些阶段

先每线程顺序累加，再用有效 mask 做 warp shuffle/归约；跨 warp 用少量 shared、barrier 后合并，跨 CTA 用多 pass 或定义明确的原子。交错取数、非合并访存、bank 冲突、循环展开和 thread coarsening 各是一种改动。尾部 N 不是 2 的幂时以恒等元或谓词处理。V100 等社区表的各次 GB/s/累计加速缺报告，不作当前卡保证。

<a id="operator-cases-softmax"></a>

## safe softmax 的必要数据和 tile 边界是什么

逐行先求 m=max(x)，再求 l=sum(exp(x−m))，归一结果为 exp(x−m)/l。大 N 分块时移动到同一最大值后合并局部分母；小 N 可由一 warp 处理一行，别的行宽需多 warp/CTA 或分段。float4 读写依赖真实地址与尾长，不能只由 N 的数值推 16 B 对齐。旧 A100 阶段时长属于社区对照，不能视作更改某条指令的独立增益。

<a id="operator-cases-transpose"></a>

## 转置以每线程、shared 中转还是地址 swizzle 实现

把行连续读入 tile，在 shared 中转后尽量连续写目标。若按列访问 float[32][32]，32-bank 模型会冲突；padding 为 33 或可逆的 XOR 置换改变 bank 映射，读取方必须用同一布局。线程内 4×4 重排可用寄存器完成局部转置，但跨线程和最终写回仍要核地址。社区转置的有效带宽、硬件参数与 NCU 百分比分母不同。

<a id="operator-cases-elementwise"></a>

## 怎样判断省一次读写是否值得增加计算

float4 做 16 B 向量访问需要对齐并处理尾部。融合 elementwise/RoPE 可省中间张量；将查表 sin/cos 改为即时计算，会改变指令量和误差。半精度、近似指数/激活应与相同参考及容差比较，并覆盖溢出、下溢和特殊值；选 GPU event 窗与实际物理流量区分有效 GB/s。

<a id="detail-67"></a>

## 940→1476 TFLOP/s 能把全部收益归给 CLC 吗

该示例的绝对比为 1476/940≈1.57；“62% of peak”“98% of cuBLAS”分母不同。另一阶梯给 62%、70%、80%、86%、98%，同时改变 stages、warp 分工、2SM 与 persistent。单独归因要固定其余开关。128×256×64 BF16 的 A、B 每级 16+32=48 KiB；3 级需 144 KiB，5 级需 240 KiB，后者超过该示例 228 KiB，在加入 epilogue、barrier 前已不合。695→940 的绝对比为 1.35，不等于每种内核的流水收益。

<a id="detail-68"></a>

## 寄存器压力、spill 与不足一波怎样区分

查 ptxas -v 的 registers、spill store/load 字节，结合实际运行 local memory traffic 与 eligible warps。-maxrregcount 降低上限可改善驻留，也会溢出、增加重算或减少 ILP；应同时扫描吞吐和正确性。尾波看输出 tile 数、可同时驻留 CTA 数和每 tile 的 K 工作。小 grid 即使每线程寄存器少也可能有空闲 SM。旧 NVFP4 GEMV 举 32 对 45 registers/thread，是否同时改变 spill、指令数与驻留需逐模块比较。

<a id="detail-69"></a>

## 增加 pipeline stage 前，先量哪个延迟

producer 取得空槽并预期正确字节，consumer 等当前 full phase；用对的空/满 barrier 保护环绕重用。等 steady state 时可用 (S−1)·T_compute 粗估可遮蔽延迟，若每轮所需字节长期超过可供带宽，增加 stage 无法提高稳态带宽。填充、排空、并发 CTA 与 cache hit 改变模型。该示例有 3–4 级 Hopper 和 5 级 Modular，是相应布局/工作集的选择。旧 Modular 五级环约 85% 的分母是该作者的 cuBLAS 对照；它没有给出任意 B200 上五级总能容纳的结论。

<a id="detail-70"></a>

## H100 模型算出 25 级，为何不能作为实际配置

给定 FP16 128×256×64，A/B 共 49152 B；按 3.35×10¹² B/s 均分 132 个 SM 得约 25.38 GB/s，49152 B≈1.94 μs，在 1.6 GHz 约 3099 cycles。每块 8 条 64×256×16 WGMMA；采用作者假设 16 cycles/条则工作 128 cycles。用原 2960 算 ceil(2960/128)+1=25，改用前述单位为 26。25×48 KiB=1200 KiB 已超一块可用共享内存，且带宽时间不是一次 miss 的独立响应延迟。4–7 级属作者经验，须按真实每 CTA 容量和 carveout 剔除非法项。

<a id="detail-71"></a>

## 4、5、7 级的实测拐点怎样选

令每 CTA shared=S×(A+B+其他每级数据)+固定区，按 shared、寄存器、线程、barrier、cluster 上限取可驻留块数的最紧约束。先用 can_implement/launch 属性过滤，再测相同输入的 stage 数，记录停顿、实际带宽、吞吐、电钟。原例列大 tile FP16 4–5、小 tile 6–7、FP8 5–8、attention KV 3–5/Q 1–2、norm 2–3；只说明应测的候选，深一级不能抵偿不可实现的容量。

<a id="detail-72"></a>

## H100 的 19.5 TB/s 与 3.35 TB/s 能相除推 kernel 速度吗

旧表把寄存器约 19.5 TB/s 标为每 SM，shared/L1 约 33 TB/s、L2 约 12 TB/s、HBM 3.35 TB/s 则用了其他层次的口径；路径、并发数、读写与单位先统一。旧 H100 配置写 132 SM、每 SM 256 KiB RF、50 MB L2、80 GB HBM3；A100 例按拓扑画出的 128 个可能 SM 与实际启用的 108 个区分。图中寄存器 1 cycle、shared 5、L2 数十、HBM 数百是旧描述，不能作为本机实测。

<a id="detail-73"></a>

## 要填满某层带宽至少需要多少在途字节

Little 定律给 bytes_in_flight≈带宽(B/s)×该路径平均延迟(s)，芯片值换算每 SM 需说明并行分配。增加每线程独立请求或向量宽度可提高并行，但受队列、寄存器、对齐和 warp 合并限制。constant 空间的总容量与每 SM 的 constant cache 大小要分别看；同一 warp 读同地址才可广播。

<a id="detail-74"></a>

## warp 活着、eligible 与 issue 三种状态怎样区别

以 32 lane 的 warp 为单位，只有等待数据和依赖已解除的 warp 才有资格发射，局部调度器再按该周期资源选 warp。分支使不同 mask 的路径先后执行或被 predication，代价按实际路径长度；“最坏慢 50%”不是通用上界。SASS 中 R/W 依赖槽及 wait mask 用于长延迟，固定 stall 限短依赖；不能从编码的延迟直接推出执行报告中的 stall 周期。

<a id="detail-75"></a>

## 两个 stream 的 kernel 会不会并行驻留

需要无依赖且有可用 threads、寄存器、shared、barrier 及匹配的 cluster 空间，发起并不保证并行。调度策略的“largest space”是作者条件性描述；并发 kernel 的尾部、资源碎片与任务大小都影响实际重叠。缩短启动开销可选 batching、CUDA graph 或融合；各自要复核正确性与独立调度边界。用同一时间轴核主机 API、GPU 开始/结束和独占/并发的设备时长。

<a id="raster-l2-bytes"></a>

## 换 tile 遍历顺序时，理论上要读几份 A、B？

用 FP16 GEMM、M=N=8192、输出 tile 128×128 作模型。输出有 64×64=4096 个 tile；一个 tile 需要 A 的 128 行穿过 K，和 B 的 128 列穿过 K。下表只计输入 A、B，未计 C、写回、尾部、关联度和系统流量。每个 MiB 为 2²⁰ B。

| K | 每 tile 两条带大小之和 | 完全不复用，4096 个 tile | A、B 均仅取一次 |
| ---: | ---: | ---: | ---: |
| 8192 | 4 MiB | 16 GiB | 256 MiB |
| 4096 | 2 MiB | 8 GiB | 128 MiB |

分组 8 行时的 4160→576 MiB 取决于行内与跨行的缓存复用。[K=4096 的两种重用假设及原始形状比较](E50006-grouped-gemm-tiles-and-mask.md#detail-27)

## 相关条目

[占用预算、周期和计数归一化](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md) · [启动几何、共享内存与可驻留块数](E50012-occupancy-and-launch-geometry.md) · [按 CTA group 与 SS/TS 选峰值 · execution-precision](../../microbench/nvidia/b300/tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#execution-precision)
