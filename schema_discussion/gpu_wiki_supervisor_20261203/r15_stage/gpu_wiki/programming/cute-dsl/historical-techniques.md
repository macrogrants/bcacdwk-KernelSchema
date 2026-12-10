# CuTe DSL · 旧卡上的设计取舍

同一 CuTe DSL 源在另一发行版或另一 tile 上可能选到不同的 copy atom、线程覆盖和 stage。下面把能改变输出或调度的原观察与其卡、版本和工作负载放在一起。

这些内部旧记录回到 atrex-kernel-agent 历史树 `ebce3d754c46287d8008352c0a012b12f4f0651c`。末列给文件名及行；以 `git ls-tree -r --name-only <rev>` 定位全路径，再用 `git show <rev>:<path>` 打开。若同名，按本行目标/工作负载与目录核对。

<a id="correctness"></a>

## 哪些变更必须重验数值和状态

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
|

[SM120 · CuTe DSL 状态、访存与编译的反例](sm120-state-and-copy-controls.md)。

<a id="history-fe8b8f66583513"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 同一 launcher 条件切换 Bx2/Bx4 copy atom 改变静态分区；非尾块通过而 T 尾部失败，须把尾块加入参考比较。 | `gdn-chunk-fwd-pitfalls.md@561-580` |
| <a id="history-e726123896226f"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 该 cache-policy 改动分别出现错误输出、正确但变慢；原报告 replay 也拉长 K1，因此绝对延迟另取同负载独立计时。 | `gdn-chunk-fwd-pitfalls.md@581-601` |
| <a id="history-2b5186ac63e2e6"></a>blackwell-geforce · nvfp4-gemm-pitfalls | 原 SM120 NVFP4 多 tile 测试暴露单 tile 遮住的错误。recast 与 stage 指针随动态迭代更新，ldmatrix 所见 stride 和同 stage 完成须独立检查。 | `nvfp4-gemm-pitfalls.md@14-40` |
| <a id="history-d3084a80f0ddf8"></a>blackwell-geforce · sm120-nvfp4-inline-ptx-gemm | 原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；对应具体失败与修复在 115–169。 | `sm120-nvfp4-inline-ptx-gemm.md@1-2` |
| <a id="history-ffc261543506b3"></a>generic · quack-gemm-epilogue | epilogue 的 bias、activation 或量化通过组合的访客/算子执行；融合需保证布局、输出 dtype 与 reference 的舍入一致。 | `quack-gemm-epilogue.md@1-8` |

同一原观察若同时涉及本题与其他题，可从 [cute-dsl 在已有旧卡案例中的适用条件](historical-techniques.md#history-0d7081d26a7577) 交叉阅读。

<a id="memory"></a>

## 访存或布局改动何时会反而变慢

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-9fd896a3e11541"></a>b200 · colfax-blackwell-gemm-part1-basics | 原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。 | `colfax-blackwell-gemm-part1-basics.md@1-6` |
| <a id="history-0a20e09b8290cb"></a>b200 · mxfp8-b200-high-performance-memory-bound-kernel | 历史 B200 MXFP8 quant 的输出含 payload 和 scale，重排后的写流量与读带宽必须同窗口比较。 | `mxfp8-b200-high-performance-memory-bound-kernel.md@1-6` |
| <a id="history-da37d03ab712b4"></a>blackwell · blackwell-cutedsl-sm100 | 把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。 | `blackwell-cutedsl-sm100.md@1-6` |
| <a id="history-4a49b7d36bd5fc"></a>blackwell · blackwell-gemm-thread-block-cluster | 两 CTA 组成配对组，同一 MMA group/资源释放需按两边 warp 的参与合同核；TMA 复制的去向另由 cluster mask 指定。 | `blackwell-gemm-thread-block-cluster.md@1-6` |
| <a id="history-f7c57780d54904"></a>blackwell · blackwell-tcgen05-gemm-from-scratch | 原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本。 | `blackwell-tcgen05-gemm-from-scratch.md@1-6` |
| <a id="history-109d68335213c7"></a>blackwell · cutedsl-nvfp4-gemm-tutorial | FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果。 | `cutedsl-nvfp4-gemm-tutorial.md@1-6` |
| <a id="history-6528dc83011808"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 4096 个元素由 96 个 consumer 以整除切分会漏写或重复。修改线程映射须显式处理余数。 | `gdn-chunk-fwd-pitfalls.md@360-384` |
| <a id="history-9957d349872dfe"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | GDN 验收含重算 preprocess 和 final state。仅输出正确、复用预处理缓存或只胜 fast-path 基线的记录不能通过完整合同。 | `gdn-chunk-fwd-pitfalls.md@526-539` |
| <a id="history-b3677653a29680"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | bf16 每元素 2 B，每线程 128-bit cp.async 要 8 个连续元素；共享目标的每行起址也须满足 16 B 对齐。 | `gdn-chunk-fwd-pitfalls.md@15-51` |
| <a id="history-754a4db29ae920"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 4.4.2 TMA pipeline 的 producer_acquire 会 elect 并登记事务，TMA 完成记入 full barrier；额外 warp 到达或绕开完整参与组，均可使 consumer 等不到正确 phase。 | `gdn-chunk-fwd-pitfalls.md@208-247` |
| <a id="history-2d550e5b7f9cd6"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 q_norm/k_norm 取 B,H,T,K 布局以便 (T,K) 切片保持连续，夹入 H 模会改变 stride。 | `gdn-chunk-fwd-pitfalls.md@70-90` |
| <a id="history-fb2f4ccf2f7dea"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 原小 tile 的串行状态依赖限制可重叠工作；warp-specialized TMA 版本正确但端到端变慢。 | `gdn-chunk-fwd-pitfalls.md@320-359` |
| <a id="history-fa2254b9390799"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 原输出 accumulator 的静态 stride 限制 64/128-bit CopyUniversalOp；较窄 32-bit 版本编过并通过该形状。 | `gdn-chunk-fwd-pitfalls.md@508-525` |
| <a id="history-3af45739101424"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 衰减对 t 可分，能消去一块 K scratch；转置 sK 还需与 LDSM atom 的取向及 128-bit 对齐匹配。 | `gdn-chunk-fwd-pitfalls.md@423-446` |
| <a id="history-57afd396af1f3c"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 该 GDN 的 V 直接标量 global 读取输给 cp.async staging；去掉 STS.U16 后仍有 LDS.U16、LDS.64 与打包操作。 | `gdn-chunk-fwd-pitfalls.md@385-404` |
| <a id="history-f7ed429742eab4"></a>blackwell-geforce · gdn-decode-pitfalls | 4.4.2 的 load cache/eviction 组合由 verifier 核；CopyOp 是基类，按 G2S 或 bulk S2G 选择具体 atom。 | `gdn-decode-pitfalls.md@65-81` |
| <a id="history-9011d9de4a7917"></a>blackwell-geforce · gdn-decode-pitfalls | DLPack bridge 需传可信对齐；recast_tensor 只改 Numeric dtype；.cg 异步拷贝的 16 B 形式不能靠缩成 8 B 满足对齐。 | `gdn-decode-pitfalls.md@31-51` |
| <a id="history-ae5a195361d20b"></a>blackwell-geforce · gdn-decode-pitfalls | 原手写 TMA mbarrier 核挂起。按初始化期望到达、expect_tx 字节、完成与翻转 phase 逐项重建。 | `gdn-decode-pitfalls.md@141-171` |
| <a id="history-91a734c3609dd8"></a>blackwell-geforce · nvfp4-gemm-pitfalls | 该历史 scale atom 的 512 B staging 中有效数据仅 64 B。是该 layout 的占用，重新排布须保持 MMA 的 scale lane 映射。 | `nvfp4-gemm-pitfalls.md@41-61` |
| <a id="history-0d7081d26a7577"></a>blackwell-geforce · sm120-gdn-decode-cpasync-cache-mode | SM120 原 GDN 将可证明的 16 B 对齐传给 DLPack 后采用 .cg 的 128-bit G2S；测量只归原 FP32 state 的流式 decode。 | `sm120-gdn-decode-cpasync-cache-mode.md@5-13` |
| <a id="history-67494c9258e857"></a>blackwell-geforce · sm120-ncu-l1-hit-rate-shared-pollution | 该 SM120 报告的 L1/TEX 总 sector 命中还含 shared 路径；判断 global/TMA 绕过 L1 应按空间拆分指标。 | `sm120-ncu-l1-hit-rate-shared-pollution.md@1-2` |
| <a id="history-ac1c67a8adfd2c"></a>generic · cutedsl-pipeline-patterns | 把 tile 的 load、MMA、TMEM drain 分到不同角色，满/空 stage 别混；可按同版 helper、atom、pipeline 的实际签名回查。 | `cutedsl-pipeline-patterns.md@1-2` |
| <a id="history-65094a1c6be9b8"></a>generic · cutlass-3x-architecture | 从 atom、tiled operation、collective 到 kernel 逐级核类型与 tile。CuTe layout 的 shape/stride 将逻辑坐标映到数据位置。 | `cutlass-3x-architecture.md@1-4` |
| <a id="history-a7e1d00460342c"></a>generic · cutlass-conv-implicit-gemm | implicit GEMM 卷积由 iterator 将输出位置、filter 位置映到输入坐标；stride/padding/dilation 与 fprop/dgrad/wgrad 决定映射。 | `cutlass-conv-implicit-gemm.md@1-4` |
| <a id="history-50bbb2aea4c1a1"></a>generic · cutlass-quantization-block-scaled | FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果。 | `cutlass-quantization-block-scaled.md@1-4` |
| <a id="history-48dac380d1e2a1"></a>generic · quack-reduction-kernels | 行规约按 lane/warp/block 分层合并，行长、连续维与最后一次 store 决定加载宽度和 shared 临时空间。 | `quack-reduction-kernels.md@1-10` |
| <a id="history-654cfa5b402ea6"></a>hopper · hopper-cutedsl-sm90 | SM90 中可由不同 warpgroup 负责 TMA 与 WGMMA，交接依赖 mbarrier 与组等待。与 SM100 的单发起者 MMA 分开。 | `hopper-cutedsl-sm90.md@1-2` |

同一原观察若同时涉及本题与其他题，可从 [cute-dsl 在已有旧卡案例中的适用条件](historical-techniques.md#history-088f0235f08918) 交叉阅读。

<a id="scheduling"></a>

## 哪些工作可以重叠，哪些必须等

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-088f0235f08918"></a>blackwell-geforce · gdn-decode-pitfalls | 原 streaming GDN 中每 CTA 的 V tile 加宽、跨 warp 拆 K、提高 L1 命中率各改变资源和重用；以同一输出和 wall clock 复核。 | `gdn-decode-pitfalls.md@102-119` |
| <a id="history-08cfa3086c56ea"></a>blackwell-geforce · sm120-moe-data-prep | 原 SM120 MoE 数据准备按 token/expert 的本地直方图与 merge 切分。低重复率下 warp 内聚合原子没有消掉跨 warp 的冲突。 | `sm120-moe-data-prep.md@12-21` |
| <a id="history-767f81f8b158a6"></a>blackwell-geforce · sm120-moe-data-prep-pitfalls | 原 MoE 直方图低重复率时 warp-aggregated atomic 省不掉跨 warp 冲突；大键集 sorting 和细分 warp 同时改变指令数、分支和占用。 | `sm120-moe-data-prep-pitfalls.md@17-55` |

同一原观察若同时涉及本题与其他题，可从 [cute-dsl 在已有旧卡案例中的适用条件](historical-techniques.md#history-57afd396af1f3c) 交叉阅读。

<a id="implementation"></a>

## 选实现时先核哪个接口或目标

| 原目标与工作负载 | 观察、约束或失败条件 | 原文及行 |
|---|---|---|
| <a id="history-85ea789e0bb5dd"></a>blackwell-geforce · cute-442-vendor-flash-attn-pitfalls | SM120 项目的 vendored flash_attn.cute 调用私有 CuTe API。旧 cutlass-dsl 4.4.2 上导入失败，依赖必须与 vendored revision 配对。 | `cute-442-vendor-flash-attn-pitfalls.md@1-2` |
| <a id="history-a8d923389e0c39"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 cute.compile warm callable 的 Constexpr 已内嵌。调用端只传运行时张量/标量，避免后续实参错位。 | `gdn-chunk-fwd-pitfalls.md@91-113` |
| <a id="history-8ef93e4bde4a8d"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 fusion 需要 acc_qS 穿过 Neumann solve。寄存器保留这组值可去掉中间 GMEM 往返。 | `gdn-chunk-fwd-pitfalls.md@189-207` |
| <a id="history-06e23b4d7f011c"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 只把逻辑搬到 @cute.jit helper 没有缩短 live range；v 外层循环使 ptxas 提前载入 32+32 个量，长寿命迭代器还可引发 spill。 | `gdn-chunk-fwd-pitfalls.md@114-131` |
| <a id="history-1b67ea2b668fd5"></a>blackwell-geforce · gdn-chunk-fwd-pitfalls | 用共享 FP32 state MMA 或 pair-V 减少部分 FFMA 并未改善该题总时长；后者在约 198 regs/thread 时压低驻留。 | `gdn-chunk-fwd-pitfalls.md@474-490` |
| <a id="history-0aa8feba8ad433"></a>blackwell-geforce · gdn-decode-pitfalls | get_value 的 MLIR 入口要求 coordinate、component 和底层 raw_value。数值 wrapper 自身不能直接替代 raw Value。 | `gdn-decode-pitfalls.md@172-192` |
| <a id="history-b1f145ee0b1c8a"></a>blackwell-geforce · gdn-decode-pitfalls | 原 RTX PRO 5000 / SM120 的 attention 快路不可借用 SM100 的 TMEM/tcgen05 选择；须核实际 backend 的 SM120 dispatch 与头维支持。 | `gdn-decode-pitfalls.md@12-30` |
| <a id="history-b38357be356561"></a>blackwell-geforce · sm120-tma-warp-spec-pitfalls | 4.4.2 现场 @cute.struct 注解需实际 DSL type；host class、迟求值注解与动态 ceil_div 的常量形参分别走不同前端路径。 | `sm120-tma-warp-spec-pitfalls.md@9-33` |
| <a id="history-70a1591bdfd14e"></a>generic · cutedsl-gemm-allreduce-fusion | 融合 GEMM/AllReduce 时需在跨设备消费每个输出片段前保证其完成与对等可见。 | `cutedsl-gemm-allreduce-fusion.md@1-7` |
| <a id="history-223a81b4f913ab"></a>generic · cutedsl-inline-ptx-patterns | DSL inline PTX 要声明结果/输入寄存器约束与副作用，并在编译出的 PTX 和同模块机器码核形态。 | `cutedsl-inline-ptx-patterns.md@1-9` |
| <a id="history-3a1ae114fa1d3d"></a>generic · cutlass-4.0-python-support | toolkit、CUTLASS release、PTX ISA 与目标 arch 各有独立门禁；编译/运行以对应版本同一模块为准。 | `cutlass-4.0-python-support.md@1-6` |
| <a id="history-d4e1e712fd3b0e"></a>generic · cutlass-fmha-mla | MLA decode 与 FMHA prefill 在 KV 表示、heads 和调度上不同，按实际 operator 入口选择。 | `cutlass-fmha-mla.md@1-4` |
| <a id="history-584501432d7e3d"></a>generic · cutlass-tile-scheduling | 固定 grid 的 persistent worker 可循环领 tile；静态步进和 CLC 动态取消/领取的终止条件不同。 | `cutlass-tile-scheduling.md@1-4` |

同一原观察若同时涉及本题与其他题，可从 [cute-dsl 在已有旧卡案例中的适用条件](historical-techniques.md#history-9957d349872dfe) 交叉阅读。

[返回编程问题](../../README.md#by-problem)

<a id="implicit-conv-axes"></a>

### 卷积 fprop 与 wgrad 的隐式 GEMM 究竟沿哪个轴归约？

旧文的 fprop 将 batch 与输出空间折到 i=q+Q(p+Pn)，GEMM 的 M=NPQ、N=输出通道、K=RSC。原示例的规约坐标是 s+S(r+R×c)。例如 P=2、Q=3、n=1、p=0、q=2，得 i=8；R=2、S=3、c=1、r=1、s=2 得 11。空间下标还须按卷积 stride/padding/dilation 映回有效输入。wgrad 固定一个滤波权重后跨 NPQ 收集梯度；若两个空间位置对它分别贡献 2 和 5，按空间 split 的结果须再合为 7。内部授权旧树 `ebce3d75`，原文件 `cutlass-conv-implicit-gemm.md`，第 48–66、295–306 行。

<!-- end implicit-conv-axes -->
