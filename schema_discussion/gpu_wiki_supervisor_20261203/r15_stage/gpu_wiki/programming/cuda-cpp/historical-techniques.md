# CUDA C++ · 旧卡上的设计取舍

修改旧 CUDA kernel 时，先核源卡的寄存器与 shared 配额、实际 dtype 及生产计时窗。下面的经验按原工作负载保留；单次 kernel 和服务级 graph 的结果各自解释。

这些内部旧记录回到 atrex-kernel-agent 历史树 `ebce3d754c46287d8008352c0a012b12f4f0651c`。末列给文件名及行；以 `git ls-tree -r --name-only <rev>` 定位全路径，再用 `git show <rev>:<path>` 打开。若同名，按本行目标/工作负载与目录核对。

<a id="correctness"></a>

## 哪些变更必须重验数值和状态

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
|

[SM120 · 用服务窗口和并发控制检验改动](sm120-serving-and-pipeline-controls.md)。

<a id="history-6701d9cb458a47"></a>blackwell · epilogue-fusion | 融合让后续操作在 accumulator drain 时消费结果，节省中间 global round trip；分片完成、跨设备同步和新增寄存器需分别核。 | `epilogue-fusion.md@3-33` |
| <a id="history-c772566a3de452"></a>blackwell · grouped-gemm | 分组 GEMM 的 M 按 expert 变，host 或 device scheduler 用组边界把全局 tile id 还原为 expert 与局部 tile；动态小组和 tail 影响利用率。排名/评测漏洞归测试边界。 | `grouped-gemm.md@9-26` |
| <a id="history-6c5ea5cd025334"></a>blackwell · software-exp | software exp 通过 range reduction 后用 FMA 多项式近似并重建指数；需与 exp2 参考核误差。SFU 需求、数据类型及负载决定原 B200/B300 可比性。 | `software-exp.md@7-21` |
| <a id="history-b84621a53b7c2a"></a>generic · gpu-memory-hierarchy | 从 workload 的读写字节、访问方向与 tile 重用估算候选优化，再按 reference 校验输出；整模型的效益仍需原服务范围。 | `gpu-memory-hierarchy.md@1-4` |

同一原观察若同时涉及本题与其他题，可从 [cuda-cpp 在已有旧卡案例中的适用条件](historical-techniques.md#history-2b5bc1cad4ad48) 交叉阅读。

<a id="memory"></a>

## 访存或布局改动何时会反而变慢

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-8de0a0460a99cd"></a>b200 · cutlass-python-blackwell-gemm-peak-performance | 原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。 | `cutlass-python-blackwell-gemm-peak-performance.md@1-6` |
| <a id="history-621bdc628a7998"></a>b200 · flash-attention-4-blackwell-hardware-imbalance | attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。 | `flash-attention-4-blackwell-hardware-imbalance.md@1-6` |
| <a id="history-8bbade75838727"></a>b200 · nvfp4-gemv | GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。 | `nvfp4-gemv.md@9-31` |
| <a id="history-c98a368be81b5d"></a>blackwell · compute-bound | 将 TMA readiness、tensor issue、非 MMA 工作及 stage 循环分离；sectors、等待和 active-cycle 指标要带原分母与真实工作负载。 | `compute-bound.md@3-6` |
| <a id="history-c591fb66f7a8f0"></a>blackwell · cuda-cpp | 把 TMA 每 stage 的预期字节与 arrive 对齐；CTA 中的单发起者发 MMA，alloc/dealloc 则需要规范指定的全 warp 参与。 | `cuda-cpp.md@7-47` |
| <a id="history-6fe464c88adc89"></a>blackwell · cute-dsl | Hopper 的 TMA/WGMMA 与 Blackwell 的 TMA/UMMA/TMEM epilogue 分工不同；哪个 warp 发起，哪个 warp 等待和回写，依具体 schedule。 | `cute-dsl.md@48-76` |
| <a id="history-1e6d2a257668dc"></a>blackwell · cute-dsl | 按 1/2SM atom 及 A/B 存储位置实例化 tiled MMA。TMA copy 附带 descriptor 和坐标，不可把普通线性偏移当坐标张量。 | `cute-dsl.md@5-18` |
| <a id="history-380d766b99e92c"></a>blackwell · deepgemm | DeepGEMM 的 Hopper 路径与 SM100 路径在 scale 打包、WGMMA/tcgen05 与 promotion 上不同；固定版本 README 要求对 scale 做 TMA 对齐与相应转置。 | `deepgemm.md@9-27` |
| <a id="history-1ebf4dab2a9a9a"></a>blackwell · flash-attention-4 | FA4 让 MMA 与 softmax/epilogue 重叠；阶段工作量、TMEM 周转及 tile 交接依固定 kernel 的调度。 | `flash-attention-4.md@9-119` |
| <a id="history-c3195c2d468ea3"></a>blackwell · flash-attention-4-warp-specialization-2cta | attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。 | `flash-attention-4-warp-specialization-2cta.md@1-6` |
| <a id="history-99931d01195b4f"></a>blackwell · flashmla | MLA 按 dense/sparse、prefill/decode 及 KV 压缩格式选路径。作者例的 FP8 token cache 另含 scale 与位置编码，不能当一块连续 BF16 的 K/V。 | `flashmla.md@9-25` |
| <a id="history-9f2ffacdc1a36e"></a>blackwell · memory-bound | GEMV 大权重流式扫过、向量或 scale 可重复使用；按流选 cache policy、对齐 load 宽度与每 CTA 寄存器预算，收益只归原 shape。 | `memory-bound.md@3-6` |
| <a id="history-f910641f785b1f"></a>blackwell · nvfp4-gemm | NVF4 与 MXF4 都能用 E2M1 payload；scale 每组的长度、UE8M0/UE4M3 表示与 global scale 分别随 kind/格式核。旧稿的一律转 UE8M0 说法由厂商表和示例 89 收窄。 | `nvfp4-gemm.md@9-26` |
| <a id="history-0941ebe00d484d"></a>blackwell · nvfp4-gemm | 原稿的 128 B TMA 对齐过宽。tensor map 对齐按实际 API 的地址、stride、interleave、swizzle 字段；示例 89 的 A/B 类型对齐为 16 B。 | `nvfp4-gemm.md@136-150` |
| <a id="history-97fabc31eb8ef9"></a>blackwell · ping-pong-scheduling | 两个工作组交错 MMA 与 epilogue/访存；只有前一份结果完成且下一块可领时才能重叠。 | `ping-pong-scheduling.md@7-36` |
| <a id="history-2decb8b56f7416"></a>blackwell · swizzling | swizzle 要同时符合 TMA descriptor、SMEM tile 布局与 consumer 的地址约定。历史“Blackwell 一律 128 B”按具体 opcode、形状和 swizzle 修正。 | `swizzling.md@5-18` |
| <a id="history-262c2eb266f678"></a>blackwell · two-cta-cooperation | 两 CTA 组成配对组，同一 MMA group/资源释放需按两边 warp 的参与合同核；TMA 复制的去向另由 cluster mask 指定。 | `two-cta-cooperation.md@3-34` |
| <a id="history-2e2ebe573e6334"></a>blackwell-geforce · nvfp4-split-k-gemv-pitfalls | 原 NVFP4 循环每步处理两个 m16n8k64，各 K 分片必须整除 128；挑 split 数时先核 K/S。 | `nvfp4-split-k-gemv-pitfalls.md@41-53` |
| <a id="history-2235ff84df2531"></a>blackwell-geforce · nvfp4-split-k-gemv-pitfalls | 档案中这版二进制直接读 CUTLASS-swizzled SF_B；沿用旧 scale 转换可错，即便 packed B 本身未变。 | `nvfp4-split-k-gemv-pitfalls.md@54-66` |
| <a id="history-e313251dd83bc3"></a>blackwell-geforce · sm120-nvfp4-decode-gemm-production-pitfalls | 加深 cold-weight GEMV 的预取会增加每 CTA 共享内存。若驻留块减少，单 warp 的延迟收益可被总并发请求数下降抵消。 | `sm120-nvfp4-decode-gemm-production-pitfalls.md@101-115` |
| <a id="history-f3acbcd61d5fe6"></a>blackwell-geforce · sm120-nvfp4-decode-gemm-production-pitfalls | 该例冲突发生在给 MMA 输出端口喂 scale 的标量 LDS；单改 padding/swizzle 可能破坏对齐与 copy layout，应核最终 scalar load。 | `sm120-nvfp4-decode-gemm-production-pitfalls.md@130-145` |
| <a id="history-480c82b526543b"></a>blackwell-geforce · sm120-rmsnorm-mlp-pdl-pitfalls | 缩小 row chunk 会重复 GEMM 启动与 scheduler 设置；等待未就绪 chunk 的 CTA 还占驻留资源，cache 标志只省部分轮询。 | `sm120-rmsnorm-mlp-pdl-pitfalls.md@70-83` |
| <a id="history-c8a0509b878880"></a>generic · flash-attention-1-to-4-gpu-evolution | attention 把 QK、softmax、PV 的异步工作和不同执行单元重叠；warp 分工与 TMEM D 在原架构下分别核，算法级比较回原输入。 | `flash-attention-1-to-4-gpu-evolution.md@1-6` |
| <a id="history-110d20cd90b3a3"></a>generic · hierarchical-reduction-memory-bound | 行规约按 lane/warp/block 分层合并，行长、连续维与最后一次 store 决定加载宽度和 shared 临时空间。 | `hierarchical-reduction-memory-bound.md@1-8` |
| <a id="history-641fcfe73806e0"></a>generic · smem-swizzling-bank-conflicts | shared swizzle 减少给定 lane-to-bank 映射冲突；CTA raster 改变 L2 tile 重用。两者作用层级不同。 | `smem-swizzling-bank-conflicts.md@1-2` |
| <a id="history-548167f3806c9a"></a>generic · thread-block-cluster | 使用 cluster launch 后 CTA 才能按 rank 访问 peer shared memory；读取前和 peer 退出前分别保证访问已经安全。 | `thread-block-cluster.md@5-22` |
| <a id="history-d00cafaadf40b8"></a>generic · warp-specialization-design-principles | SM90 中可由不同 warpgroup 负责 TMA 与 WGMMA，交接依赖 mbarrier 与组等待。与 SM100 的单发起者 MMA 分开。 | `warp-specialization-design-principles.md@1-8` |
| <a id="history-04ec861555e4a2"></a>hopper · cluster-level-reduction | 使用 cluster launch 后 CTA 才能按 rank 访问 peer shared memory；读取前和 peer 退出前分别保证访问已经安全。 | `cluster-level-reduction.md@3-25` |
| <a id="history-1d55493f88117b"></a>hopper · hopper-optimization-insights | SM90 侧 TMA 与 WGMMA 的生产消费要分别核 transaction、warpgroup commit/wait 和最后一次 output store。 | `hopper-optimization-insights.md@1-8` |
| <a id="history-961a8ef340b040"></a>hopper · seesaw-warpgroup-scheduling | Hopper persistent/Seesaw 用两组错开 QK、softmax 和 PV 以填补 pipeline 空隙；具体有效性依寄存器、原 KV shape 与 warmup。 | `seesaw-warpgroup-scheduling.md@9-17` |
| <a id="history-096199dd192bcf"></a>hopper · tma-tensor-memory-accelerator | TMA load 的主机 descriptor 限定形状与 strides。epilogue 的 shared→global store 使用单独的提交/完成协议，重用源 buffer 前要等待。 | `tma-tensor-memory-accelerator.md@3-33` |
| <a id="history-b824a9f0091f61"></a>hopper · warp-specialization | SM90 TMA producer 与 WGMMA consumer 以 mbarrier 协调，WGMMA 的一个 warpgroup 为 128 线程；寄存器重分配依角色。 | `warp-specialization.md@3-22` |

同一原观察若同时涉及本题与其他题，可从 [cuda-cpp 在已有旧卡案例中的适用条件](historical-techniques.md#history-199a1333a318ab) 交叉阅读。

<a id="scheduling"></a>

## 哪些工作可以重叠，哪些必须等

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-09a431af90033f"></a>blackwell · chunk-parallelism | 切分工作提升并行度但引入中间状态与合并。调 tile 前先查相邻 lane 的地址和 transaction，按原逻辑字节核带宽。 | `chunk-parallelism.md@7-37` |
| <a id="history-057aa5c5055b69"></a>blackwell · nvfp4-gemm | 原 SM100 NVFP4 使用 ptr-array warp-specialized schedule，stage 中分别存 A/B 与 SFA/SFB；SM103 的输入和运行检查回各自 collective。 | `nvfp4-gemm.md@27-56` |
| <a id="history-b4274dbb4723ce"></a>blackwell · pipeline-stages | 多级共享环用 stage index 与 parity 回收；增 stage 增加每 CTA 占用，必须给尾轮 drain 留出正确的 full/empty 状态。 | `pipeline-stages.md@7-18` |
| <a id="history-3686476ddd67a0"></a>blackwell · programmatic-dependent-launch | PDL 是 producer/consumer kernel 间依赖的启动机制；在消费区域前放置设备端依赖等待。 | `programmatic-dependent-launch.md@3-23` |
| <a id="history-e27721a604b5bf"></a>blackwell · tensor-core-volta-to-blackwell | WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。 | `tensor-core-volta-to-blackwell.md@1-6` |
| <a id="history-5817c161b55bad"></a>blackwell-geforce · nvfp4-split-k-gemv-pitfalls | Split-K 按 K 分片并合并 partial；Stream-K 调度同样可能担负 partial 协调，叠加时核额外流量与同步。 | `nvfp4-split-k-gemv-pitfalls.md@94-107` |
| <a id="history-1cb1ad82e229ce"></a>generic · async-global-to-shared-copy | 异步 global→shared 可省中转寄存器，双缓冲消费前仍须等待对应 group 并同步参与线程。 | `async-global-to-shared-copy.md@5-10` |
| <a id="history-d9292ba378697d"></a>generic · gpu-architecture-deep-dive | CTA grid 映射到物理 SM 由设备调度，warp 内 divergent path 及 block 资源影响可用并发；设备上限归原卡页。 | `gpu-architecture-deep-dive.md@1-6` |
| <a id="history-718ed045e88177"></a>generic · gpu-execution-model | CTA grid 映射到物理 SM 由设备调度，warp 内 divergent path 及 block 资源影响可用并发；设备上限归原卡页。 | `gpu-execution-model.md@1-2` |
| <a id="history-708e4048546825"></a>generic · gpu-instruction-optimization | WMMA 的片段接口、mma.sync 的 lane fragment、wgmma 的四 warp 参与及 tcgen05 的 TMEM D 是不同世代合同；PTX 到 SASS 的细节用版本化构建核。 | `gpu-instruction-optimization.md@1-2` |
| <a id="history-2bcf00b0c8b366"></a>generic · register-pressure-warp-occupancy | 每块的寄存器、共享 stage 与最大驻留 CTA 共同限制 occupancy；调整 stage 深度后查 ptxas 资源与真实 launch。 | `register-pressure-warp-occupancy.md@1-8` |
| <a id="history-2e9f235321ce51"></a>hopper · dsm-crossover-fp8-dequant | 原 H800 FP8 MLA 的 DSM crossover 让两 CTA 各自解量化一部分 token，再把半块供 peer 消费；多出的同步与单 CTA 版本分开比较。 | `dsm-crossover-fp8-dequant.md@9-17` |

同一原观察若同时涉及本题与其他题，可从 [cuda-cpp 在已有旧卡案例中的适用条件](historical-techniques.md#history-19b51a7382d206) · [ptx 在已有旧卡案例中的适用条件](../ptx/historical-techniques.md#history-065f6e5a9ceaf5) 交叉阅读。

<a id="implementation"></a>

## 选实现时先核哪个接口或目标

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-55fe105142b358"></a>b200 · gdn-decode-kernel-no-tensor-core | 单 token GDN decode 与成块 prefill 的状态依赖和有效矩阵规模不同。分开核 tile 并验证最终 state。 | `gdn-decode-kernel-no-tensor-core.md@1-6` |
| <a id="history-19b51a7382d206"></a>blackwell · cute-dsl | TMEM 容纳 accumulator；CUDA ALU 使用前要从 TMEM 读到寄存器。双缓冲须让前一块完成 drain 才覆盖，还要为两块各留足列。 | `cute-dsl.md@19-31` |
| <a id="history-199a1333a318ab"></a>blackwell · fused-moe | 两个 expert projection 共享输入 X，可同时计算 gate、up 后做 activation×up；输入 tile 复用须保住两组 accumulator、路由与输出的对应关系。 | `fused-moe.md@9-39` |
| <a id="history-5fa285ad1ffae3"></a>blackwell · gated-delta-net | Gated DeltaNet 用上一个 token 状态更新当前状态；chunk prefill 可把块内工作变为矩阵运算，decode 仍要返回正确最终状态。 | `gated-delta-net.md@9-22` |
| <a id="history-da066e043c867e"></a>blackwell · low-sm-utilization | CLC worker 先执行自己的 work tile，再处理被取消的未启动 cluster；终止由 cancel 结果决定。MoE 不均衡和末波会改变可节省的空闲。 | `low-sm-utilization.md@3-6` |
| <a id="history-5cb5957cac9d66"></a>blackwell · nsa | NSA 的压缩、选择和局部 sliding-window 是不同的数据通路；块选取引入 metadata 和合并代价，论文速度只归原模型与输入。 | `nsa.md@9-33` |
| <a id="history-db82fb91c70098"></a>blackwell · nvidia-cuda-toolkit-blackwell-support | toolkit、CUTLASS release、PTX ISA 与目标 arch 各有独立门禁；编译/运行以对应版本同一模块为准。 | `nvidia-cuda-toolkit-blackwell-support.md@1-6` |
| <a id="history-179c058c9afa7e"></a>blackwell · qwen3.5-gdn-prefill-kernel-optimization | 单 token GDN decode 与成块 prefill 的状态依赖和有效矩阵规模不同。分开核 tile 并验证最终 state。 | `qwen3.5-gdn-prefill-kernel-optimization.md@1-6` |
| <a id="history-2b5bc1cad4ad48"></a>blackwell · tail-effect | 最后一波 tile 数不满可产生 SM 空闲。修改 raster、grouping 或细分 K 同时会改变 L2 重用、reduce 和调度开销。 | `tail-effect.md@3-6` |
| <a id="history-8a3d44a115d739"></a>blackwell · tma-gather-sparse-decode | 原 sparse decode 遇到离散 KV token，gather4 合并四个坐标。性能表区分原卡与工作负载；实际合法的坐标、完成机制见对应 PTX。 | `tma-gather-sparse-decode.md@9-25` |
| <a id="history-d4640e8abc4bd5"></a>blackwell · wgmma-to-tcgen05 | 从 WGMMA 迁移至 tcgen05 需把 D 改用 TMEM 并重做读回和 group 完成协议。swizzle、单次 M/N/K 必须按 descriptor 与 variant 核，无统一 128 B 规则。 | `wgmma-to-tcgen05.md@13-26` |
| <a id="history-64e42e4ca4665b"></a>blackwell-geforce · nvfp4-split-k-gemv-pitfalls | C1 外面新包 custom op 会改变图节点和编译边界。即使内部仍调 CUTLASS，也需复查逐 prompt 输出。 | `nvfp4-split-k-gemv-pitfalls.md@80-93` |
| <a id="history-7a437fc2652d9f"></a>blackwell-geforce · nvfp4-split-k-gemv-pitfalls | CUDA Graph 下对比相同服务配置、prompt 正确性和两种顺序的 TPOT；冷算子、中间 fallback 或历史基线的胜负不能替代这项检验。 | `nvfp4-split-k-gemv-pitfalls.md@26-40` |
| <a id="history-5a28f1878fa459"></a>blackwell-geforce · nvfp4-split-k-gemv-pitfalls | SM120 小 M 的 split-K 先看 N 方向 CTA 数；N 已提供足量 tile 时，拆 K 只增 partial workspace、二次 reduce 与依赖边。 | `nvfp4-split-k-gemv-pitfalls.md@12-25` |
| <a id="history-aa698febea2439"></a>blackwell-geforce · nvfp4-split-k-gemv-pitfalls | 把 split-K partial workspace 的申请移出 graph capture/replay 热段，并按存活期复用。 | `nvfp4-split-k-gemv-pitfalls.md@67-79` |
| <a id="history-aeb562a56318a9"></a>blackwell-geforce · sm120-nvfp4-decode-gemm-production-pitfalls | 历史 b12x tactic 对 M bucket 敏感；仅按 N/K 的 dispatch 无法保证 symbolic M 的其余桶适用。 | `sm120-nvfp4-decode-gemm-production-pitfalls.md@86-100` |
| <a id="history-9431528932f63f"></a>blackwell-geforce · sm120-rmsnorm-mlp-pdl-fusion-report | 原 SM120 NVFP4 decode 与 RMSNorm/MLP 比较将 split-K、workspace 或 PDL 的组件计时再接同配置 graph replay、prompt 精度和服务延迟。逐失败条件见 91–114。 | `sm120-rmsnorm-mlp-pdl-fusion-report.md@1-6` |
| <a id="history-a366f2f4de3898"></a>blackwell-geforce · sm120-rmsnorm-mlp-pdl-pitfalls | PDL 可提前启动消费者。读 input_fp4/input_sf 前需等生产完成；只有整 A 一个信号时，可消费的粒度也是整 A。 | `sm120-rmsnorm-mlp-pdl-pitfalls.md@11-25` |
| <a id="history-80a5a3d290491a"></a>blackwell-geforce · sm120-rmsnorm-mlp-pdl-pitfalls | 该 fused/PDL 试验的 kernel、component 与端到端 TTFT 使用不同窗口；次序翻转或较差的组件路径都须单独保留。 | `sm120-rmsnorm-mlp-pdl-pitfalls.md@41-55` |
| <a id="history-17ee8fc0db1fe1"></a>blackwell-ultra · blackwell-tensor-core-analysis-b300 | 旧稿将 K96 限成仅 2CTA。CuTe 两种 CTA 组均有 K96 traits 且本地两个组都发出机器指令；规范/实际运行分层见 target 争议。 | `blackwell-tensor-core-analysis-b300.md@1-6` |
| <a id="history-304c7ff1071cee"></a>generic · flashinfer-efficient-attention-engine | FlashInfer 的 JIT 生成/外部 cubin 加载是不同后端；记录 target、数据布局、最终选择函数及缓存的模块版本。 | `flashinfer-efficient-attention-engine.md@1-6` |
| <a id="history-eff08ffe23a8b3"></a>generic · l2-cache-persistence | stream 的 L2 access policy window 区分 reuse 与 streaming；命中比例和窗口字节受实际 set-aside 与竞争限制。 | `l2-cache-persistence.md@5-9` |
| <a id="history-3703a98d722ac7"></a>generic · low-precision-accumulation-strategies | 低精度输入不决定每一步 accumulator 舍入。以输入可判别的累积变化和最终 dtype 回读区分周期性 promotion。 | `low-precision-accumulation-strategies.md@1-6` |
| <a id="history-dd4fad86780c1a"></a>hopper · split-kv-tile-scheduler | Split-KV 先按 KV 段产生 partial_O 与 log-sum-exp，再按每段归一化权重合并。分得太细会增 combine。 | `split-kv-tile-scheduler.md@9-12` |

[返回编程问题](../../README.md#by-problem)
