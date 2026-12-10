# E70012　SM120 的状态、copy 宽度和 TMA 代价

SM120 上把 recurrent state 在 K-last/V-last 间改排，会同时改内层连续轴、可用 copy width、warp 分工和寄存器压力。验证时改变相邻 k 与 v 的元素值，核本步输出和下一步读回的状态；只测一个全零初值不能识别写回 layout 错误。

适用条件为 CuTe DSL，SM120 历史库与运行窗，按具体 cache/stride/参与者判读。

<a id="contract"></a>

## 输入和验证

TMA 和另一个 copy 设计需要已满足的对齐、有效行、producer 数、stage 预算与可驻留 CTA。高 L1/L2 命中率本身不能证明 DRAM 已饱和；在同一具体 kernel 比较请求/实际字节、有效 warp 与时间。

<a id="correctness"></a>

## 哪些变更必须重验数值和状态

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 同一 launcher 条件切换 Bx2/Bx4 copy atom 改变静态分区；非尾块通过而 T 尾部失败，须把尾块加入参考比较 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 该 cache-policy 改动分别出现错误输出、正确但变慢；报告 replay 也拉长 K1，因此绝对延迟另取同负载独立计时 |
| blackwell-geforce · nvfp4-gemm-pitfalls | 原 SM120 NVFP4 多 tile 测试暴露单 tile 遮住的错误。recast 与 stage 指针随动态迭代更新，ldmatrix 所见 stride 和同 stage 完成须独立检查 |
| blackwell-geforce · sm120-nvfp4-inline-ptx-gemm | 原 SM120 的 CuTe DSL attention、GDN、MoE、NVFP4 案例需以项目版本、输出/最终状态和尾块为验收条件；具体失败与修复见下文 [JIT 编译签名](#version-abi) 至 [客户端注意力快路径](#attention-route) |
| generic · quack-gemm-epilogue | epilogue 的 bias、activation 或量化通过组合的访客/算子执行；融合需保证布局、输出 dtype 与 reference 的舍入一致 |

<a id="detail-3"></a>

<a id="detail-6"></a>
<a id="detail-8"></a>

在 GDN 连续处理两个 chunk 时，第二个 chunk 应从第一个的最终 state 开始。尾行不满 tile 时，逐元素比较输出与最终 state，可发现只在 padding 或跨 chunk 交接发生的错误。

<a id="memory"></a>

## 访存或布局改动何时会反而变慢

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| b200 · colfax-blackwell-gemm-part1-basics | 原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本 |
| b200 · mxfp8-b200-high-performance-memory-bound-kernel | 历史 B200 MXFP8 quant 的输出含 payload 和 scale，重排后的写流量与读带宽必须同窗口比较 |
| blackwell · blackwell-gemm-thread-block-cluster | 两 CTA 组成配对组，同一 MMA group/资源释放需按两边 warp 的参与合同核；TMA 复制的去向另由 cluster mask 指定 |
| blackwell · blackwell-tcgen05-gemm-from-scratch | 原 B200 教程分步比较单 tile、TMA、persistent/CLC 与流水；最终百分比属于作者的 problem shape 与库基线。双缓冲要核资源成本 |
| blackwell · cutedsl-nvfp4-gemm-tutorial | FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 4096 个元素由 96 个 consumer 以整除切分会漏写或重复。修改线程映射须显式处理余数 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | GDN 验收含重算 preprocess 和 final state。仅输出正确、复用预处理缓存或只胜 fast-path 基线的记录不能通过完整合同 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | bf16 每元素 2 B，每线程 128-bit cp.async 要 8 个连续元素；共享目标的每行起址也须满足 16 B 对齐 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 4.4.2 TMA pipeline 的 producer_acquire 会 elect 并登记事务，TMA 完成记入 full barrier；额外 warp 到达或绕开完整参与组，均可使 consumer 等不到正确 phase |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 q_norm/k_norm 取 B,H,T,K 布局以便 (T,K) 切片保持连续，夹入 H 模会改变 stride |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 原小 tile 的串行状态依赖限制可重叠工作；warp-specialized TMA 版本正确但端到端变慢 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 原输出 accumulator 的静态 stride 限制 64/128-bit CopyUniversalOp；较窄 32-bit 版本编过并通过该形状 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 衰减对 t 可分，能消去一块 K scratch；转置 sK 还需与 LDSM atom 的取向及 128-bit 对齐匹配 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 该 GDN 的 V 直接标量 global 读取输给 cp.async staging；去掉 STS.U16 后仍有 LDS.U16、LDS.64 与打包操作 |
| blackwell-geforce · gdn-decode-pitfalls | 4.4.2 的 load cache/eviction 组合由 verifier 核；CopyOp 是基类，按 G2S 或 bulk S2G 选择具体 atom |
| blackwell-geforce · gdn-decode-pitfalls | DLPack bridge 需传可信对齐；recast_tensor 只改 Numeric dtype；.cg 异步拷贝的 16 B 形式不能靠缩成 8 B 满足对齐 |
| blackwell-geforce · gdn-decode-pitfalls | 原手写 TMA mbarrier 核挂起。按初始化期望到达、expect_tx 字节、完成与翻转 phase 逐项重建 |
| blackwell-geforce · nvfp4-gemm-pitfalls | 该历史 scale atom 的 512 B staging 中有效数据仅 64 B。是该 layout 的占用，重新排布须保持 MMA 的 scale lane 映射 |
| blackwell-geforce · sm120-gdn-decode-cpasync-cache-mode | SM120 原 GDN 将可证明的 16 B 对齐传给 DLPack 后采用 .cg 的 128-bit G2S；测量只归原 FP32 state 的流式 decode |
| blackwell-geforce · sm120-ncu-l1-hit-rate-shared-pollution | 该 SM120 报告的 L1/TEX 总 sector 命中还含 shared 路径；判断 global/TMA 绕过 L1 应按空间拆分指标 |
| generic · cutlass-3x-architecture | 从 atom、tiled operation、collective 到 kernel 逐级核类型与 tile。CuTe layout 的 shape/stride 将逻辑坐标映到数据位置 |
| generic · cutlass-conv-implicit-gemm | implicit GEMM 卷积由 iterator 将输出位置、filter 位置映到输入坐标；stride/padding/dilation 与 fprop/dgrad/wgrad 决定映射 |
| generic · cutlass-quantization-block-scaled | FP4 payload、scale 表示和物理 scale layout 分列。UE8M0/32 与 UE4M3/16 依 MMA kind 配对；用独立解包参考核结果 |
| generic · quack-reduction-kernels | 行规约按 lane/warp/block 分层合并，行长、连续维与最后一次 store 决定加载宽度和 shared 临时空间 |
| hopper · hopper-cutedsl-sm90 | SM90 中可由不同 warpgroup 负责 TMA 与 WGMMA，交接依赖 mbarrier 与组等待。与 SM100 的单发起者 MMA 分开 |

<a id="scheduling"></a>

## 哪些工作可以重叠，哪些必须等

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| blackwell-geforce · gdn-decode-pitfalls | 原 streaming GDN 中每 CTA 的 V tile 加宽、跨 warp 拆 K、提高 L1 命中率各改变资源和重用；以同一输出和 wall clock 复核 |
| blackwell-geforce · sm120-moe-data-prep | 原 SM120 MoE 数据准备按 token/expert 的本地直方图与 merge 切分。低重复率下 warp 内聚合原子没有消掉跨 warp 的冲突 |
| blackwell-geforce · sm120-moe-data-prep-pitfalls | 原 MoE 直方图低重复率时 warp-aggregated atomic 省不掉跨 warp 冲突；大键集 sorting 和细分 warp 同时改变指令数、分支和占用 |

<a id="implementation"></a>

## 选实现时先核哪个接口或目标

| 原目标与工作负载 | 观察、约束或失败条件 |
| --- | --- |
| blackwell-geforce · cute-442-vendor-flash-attn-pitfalls | SM120 项目的 vendored flash_attn.cute 调用私有 CuTe API。旧 cutlass-dsl 4.4.2 上导入失败，依赖必须与 vendored revision 配对 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 cute.compile warm callable 的 Constexpr 已内嵌。调用端只传运行时张量/标量，避免后续实参错位 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 原 fusion 需要 acc_qS 穿过 Neumann solve。寄存器保留这组值可去掉中间 GMEM 往返 |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 只把逻辑搬到 @cute.jit helper 没有缩短 live range；v 外层循环使 ptxas 提前载入 32+32 个量，长寿命迭代器还可引发 spill |
| blackwell-geforce · gdn-chunk-fwd-pitfalls | 用共享 FP32 state MMA 或 pair-V 减少部分 FFMA 并未改善该题总时长；后者在约 198 regs/thread 时压低驻留 |
| blackwell-geforce · gdn-decode-pitfalls | get_value 的 MLIR 入口要求 coordinate、component 和底层 raw_value。数值 wrapper 自身不能直接替代 raw Value |
| blackwell-geforce · gdn-decode-pitfalls | 原 RTX PRO 5000 / SM120 的 attention 快路不可借用 SM100 的 TMEM/tcgen05 选择；须核实际 backend 的 SM120 dispatch 与头维支持 |
| blackwell-geforce · sm120-tma-warp-spec-pitfalls | 4.4.2 现场 @cute.struct 注解需实际 DSL type；host class、迟求值注解与动态 ceil_div 的常量形参分别走不同前端路径 |
| generic · cutedsl-gemm-allreduce-fusion | 融合 GEMM/AllReduce 时需在跨设备消费每个输出片段前保证其完成与对等可见 |
| generic · cutedsl-inline-ptx-patterns | DSL inline PTX 要声明结果/输入寄存器约束与副作用，并在编译出的 PTX 和同模块机器码核形态 |
| generic · cutlass-4.0-python-support | toolkit、CUTLASS release、PTX ISA 与目标 arch 各有独立门禁；编译/运行以对应版本同一模块为准 |
| generic · cutlass-fmha-mla | MLA decode 与 FMHA prefill 在 KV 表示、heads 和调度上不同，按实际 operator 入口选择 |
| generic · cutlass-tile-scheduling | 固定 grid 的 persistent worker 可循环领 tile；静态步进和 CLC 动态取消/领取的终止条件不同 |

<a id="detail-9"></a>

## 接口表列出的 atom 和 dtype 该怎样组合

MmaF16BF16Op 构造 Blackwell MMA 操作，cute.gemm 以所选 tiled MMA、累加器和 A/B 视图发起。cp.async 与 S2G CopyReduceBulkTensorTileS2GOp 的方向、完成协议不同。教程列有 FP64/32、TF32、FP16/BF16、FP8、NVFP4/MXFP4/6/8、I8/I4/二值及 JitArgument/DynamicExpression 适配；每个 atom 要核架构、输入与累加类型，名单不能证明任意笛卡尔组合可运行。

<a id="version-abi"></a>

## JIT 编译时的签名和 warm executor 为什么不同

旧 cutlass-dsl 4.4.2 与 vendored flash-attn.cute 的内部 API 可不兼容，先按 vendor revision 的实际依赖重现。cute.compile 的冷调用需要编译期参数；返回 executor 中已固化的 Constexpr 不在 warm 运行时 ABI 中，只传声明所需的动态 tensors/Int32，并保留顺序。不要拿一次成功导入替代这一检查。

<a id="copy-align"></a>

## BF16 的 128-bit cp.async 如何同时满足线程载荷和每行对齐

每线程 16 B 对应连续 8 个 BF16，该示例的 (1,4) val_layout 只有 8 B。shared 下一行也要保持 16 B：K=128 时 row stride 改为 136 可保持 8 元素对齐，改为 130 不行。K/Q 归一化张量若按 (B,H,T,K) 存储，固定 B/H 后的 (T,K) 更容易给出连续内轴；DLpack 标记的对齐仍必须真实成立。原 .cg 普通 cp.async 只允许 16 B 的形式，直接把该 atom 改成 8 B 并不能作为合法回退。

<a id="tma-participation"></a>

## TMA 的 full barrier 少了哪一次到达会挂起

在所记版本中，PipelineTmaAsync 的 producer_acquire 已按参与者设置预期事务，TMA 自身完成相应字节，producer_commit 可为空操作。只让 tidx==0 进入另有 warp 级选举的 producer 通路、或向同一 barrier 任意再加到达，都会改变本 phase 的记账。该 SM120/4.4.2 SF 实验选择独立普通 cp.async 的 commit/wait，让 SF 与原 TMA 的固定 tx_count 各自完成。迁到别版应重新读实际 pipeline 类。

<a id="tma-small"></a>

## 用一个小 tile 证明输出正确后还缺什么

串行 state 依赖、额外同步与低驻留可能使 TMA+warp-specialization 在小 tile 比旧 cp.async 更慢，即便输出相同。4096 个值由 96 个 consumer 整除切分会留 64 个余项；应明确分配尾部并检查每个位置只写一次。GDN 的最终验收还含 final_state，并要求指定的预处理每次重算，只有输出的 harness 不足。

<a id="state-dataflow"></a>

## 怎样决定 GDN 的 K、V 与 FP32 state 应放在哪里

V 只用一次不自动适合逐元素 global 读，先核它是否真走 vector load。消掉 STS.U16 后还要看 LDS、pack 和 barrier。Kᵀ·diag(decay)·V 的衰减沿 token 维可交换到 V 上，能去掉一块 K scratch；若坚持转置 K，则 LDSM 的 atom 取向和指针对齐均要随新布局改变。旧实验以寄存器保持 FP32 state，只将 BF16 MMA 的桥接值走 shared。融合后短寿命 acc_qS 若能跨两个阶段保留可省一次 global 往返；更宽输出仍要核 register fragment 与 GMEM 两侧都连续。

<a id="register-cliff"></a>

## 为什么减了 shared 或多加一个 iterator 反而变慢

CuTe DSL 的 helper 被内联时，拆函数不会自动缩短值的实际活跃区间。原 GDN 试验中，v-outer/t-inner 会使多组 state 同时活跃；交换循环后再添加 iterator，而不是在已接近寄存器极限的版本中叠加。原形状 BV=16 是可用控制；更大 BV 可能使驻留下降，或让 L1 hit 上升而 wall 不变。拆 K 到多个 warp 后还需 shared 跨 warp 归约，省掉的局部等待须与这份开销同窗对比。

<a id="validate-loop"></a>

## 为什么只跑一个 tile、只看 NCU 或只开缓存会误判

多 tile 会暴露静态视图在动态 K 循环里被错误复用、五维 shared 切片与 LDSM 物理地址不符等问题。用两个不同的 K tile 和各自 scale，核完整输出/状态；若复算是 ABI 要求，不能缓存 K0/K_inv 代替本次计算。Copy atom 的 Bx2/Bx4 改变静态布局时应分别编译 launcher。缓存提示、寄存器双缓冲或 K 手动展开既要过同输入数值，也要过原基线：NCU 的 bytes/duration 可解释其本次采集，生产时延另在同进程配对或时间线取得。

<a id="frontend-details"></a>

## 哪些是 SM120/历史 DSL 使用边界，哪些是硬件能力

SM120 与 SM100 数据路径不能按 Blackwell 名称互换。旧版示例中的 get_value 需要坐标/分量并消费底层 raw_value，不能把 Numeric proxy 当作原始 MLIR value；recast_tensor 改元素 Numeric 表示，不是任意修改为 vector 类型。cpasync.CopyOp 是抽象基类，需选具体方向。cache operator 与显式 L1 eviction hint 的组合受语法限制。4.4.2 的 cute.struct/MemRange 有标注求值、构造位置和 kernel 形参适用边界；字符串化注解或不合法动态 Int32 ceil_div 会在前端/MLIR 被拒。应先用最小原调用验证，再把失败归因于某条设备指令。

<a id="cache-shared"></a>

## L1/TEX 的综合命中率能否证明 global load 命中

旧 SM120 工作负载包含 shared 操作和极少的控制性 global load。综合 sector hit rate 可非零，即使目标 global 路径是流式。要解释 global 读取，仅用对应 global LSU 的 lookup_hit 与 lookup_miss 形成 hit/(hit+miss)，分母为零时留缺项；再比较 DRAM/L2 的所采字节和同一时间窗。不能用提高/降低某个百分比代替 wall time。

<a id="scale-storage"></a>

## scale buffer 的分配字节都是逻辑 scale 吗

旧 SM120 某个布局的 SF 每个 atom/stage 占 512 B，真正携带值的是其中 64 B；其余由索引和广播布局形成。若改成较紧凑表示，要连同 MMA 的 lane→scale 映射验证，不能只减小分配大小。这个 8 倍差只属于文中那一布局。

<a id="attention-route"></a>

## 客户端架构可否继承服务端的注意力快路径

在旧 SM120 案例，已安装的上层 varlen API 未选择期待的优化内核。固定 batch、GQA 头数、head_dim、causal 条件，核真正的函数和 device target，再比较单个路径与混合方案。函数名与支持列表本身不证明该输入得到快路径。

<a id="detail-21"></a>

## 同页哪些 SM120 TMA 方案真正运行、哪些仅设计

原记放弃 warp specialization 的三方案中，D-1 实际挂起（与原章后文“二者都可行”的说法冲突），D-2 每 warp 独有缓冲/管线仍标 untested，D-3 已排除；细节见[下文三个方案对照](#sm120-pipeline-history-three)。

<a id="detail-22"></a>

## SM120 chunk GDN 与 MoE 的证据分界

<a id="detail-23"></a>
<a id="detail-24"></a>

原项目涉及 SM120 的 GDN 与 MoE 算子，以下各节数据按作者所列卡型、编译分支与输入保留；局部源码、静态资源、数值正确性与实机墙钟分属不同证据。

<a id="gdn-streaming-counters"></a>

## GDN decode 的高 L1/L2 命中能证明 DRAM 已饱和吗

作者在 SM120 的 `T=1` 状态窗观察原路径 L1 hit 约 81%（约 411 GB/s）、L2 throughput 约 96%、DRAM 仅约 34%。流式大数据与可复用小 scale 应分开评估，提高 L1 hit 不一定拉高 HBM 带宽；明确 128-bit 对齐后应改用合适的 `cp.async` GLOBAL 路径。V13 的 Max BW 约 87.7%，将 `BV=8` 改 16 后约 87.24%，L1 hit 33%→53% 而 wall 近似。旧项目的 `L2 > 95%`、`DRAM < 50%`、`L1 > 50%` 属该 case 的排查条件；进一步调内联向量读预计增 1–3 个百分点，属待验估计。

<a id="sm120-nvfp4-persistent-contract"></a>

## 这一 persistent 实例实际使用多少 warp 和 shared

旧 RTX PRO 5000 的 SM120 v43 persistent 用 110 CTA、每 CTA 288 threads（1 producer warp + 8 consumer warp）、tile `128×128×128`、4 stages、168 regs/thread，shared 约 74 KB；每 warp 每 `k_block` 用 `2×8` 个 `m16n8k64` 压缩算子。该 SM120 路径采用 warp MMA 与显式 shared→register，不可套用 SM100 的 TMEM 读写。

<a id="sm120-nvfp4-persistent-changes"></a>

## 从早期逐字节 scale 到后期四 stage，哪个改变了可用容量

作者称原 scale tile 按分散布局存放时约有 8 倍占位；改为按实际 CTA 消费打包并以 `Uint32`（而非逐字节 LDS）读取后，每 stage 释放约 21 KB，才容得下 `BLOCK_K=128` 与 4 stages。v40 尝试合作装 SF 并每 K 轮跨 warp 同步，反而慢约 4%。

<a id="sm120-nvfp4-persistent-performance"></a>

## 同一 4096³ 中 v43 与 CUTLASS 用什么分子比较

`4096³` 的作者表给出 v15/v32/v38/v43/CUTLASS 为 `66/338/426/581/808 TFLOP/s`，折算 `v43/v15 ≈ 8.80`、`v43/CUTLASS ≈ 71.9%`（原文保留约 8.7×、71% 的近似写法），v43 `rel_err` 为 `6.2e−7`。该窗 L2 throughput 约 94%，Tensor pipe util 从 29% 升至 56%，issue active 从一中间方案的 27% 降至 21%；单个计数均不能独立归因瓶颈。

<a id="sm120-nvfp4-persistent-future"></a>

## 尚未实施的 pingpong 或预取可算作多大收益

作者将 pingpong、进一步细分数据角色列为后续方案；凡未提供同条件完整构建、数值与计时的设想，都不能计入 v43 成绩。关于手工 K tile 寄存器预取引入的数值偏差，见[下文片段兼容性](#sm120-nvfp4-errors-fragment)。

<a id="sm120-nvfp4-errors-sf"></a>

## 为什么将 recast 移出循环可能取错 stage

`recast_tensor` 视图必须建在会更新当前 stage 指针的动态迭代内，否则 alias 会一直指回旧槽；生产与消费的逻辑索引也必须一致。同一案例中通过打包 scale 释放约 21 KB/stage 容量的改动见[上文容量变化](#sm120-nvfp4-persistent-changes)。

<a id="sm120-nvfp4-errors-protocol"></a>

## TMA 与 cp.async 的完成可以用同一 commit 修复吗

不能。在该版中 TMA 负责 payload 并走 transaction barrier，scale 的 `cp.async` 属另一套完成协议；单靠 `PipelineTmaAsync` 的 `producer_commit` 或把 `cp.async.bulk`/`cp.async` 的完成等同于 TMA，都会挂起或得到约 1 的 `rel_err`。每轮 drain 与交棒须核对同一 barrier、memory scope 与实际字节数。

<a id="sm120-nvfp4-errors-fragment"></a>

## 哪一种看似相同的 tile 仍会给出错误结果

原五维 layout 把 `k_block` 插为内部维，由此切出表面同为 `16×32` 的视图并不保证与 `ldmatrix` 的物理 stride/lane 映射兼容，作者测得约 `5e−3` `rel_err`。此外，手工对 K tile 做寄存器预取会改变活区与数据顺序，`4096³` 的特定试验曾出现约 `3.8e−4` `rel_err`；应先过完整数值对比再改流水。

<a id="sm120-nvfp4-errors-check"></a>

## 复测的资源、同步与结果怎样一起保存

复测 v43 这类 SM120 kernel 时，须将启动几何与资源配置（如上文 `110 CTA`、`288 threads`、`168 regs/thread`、约 `74 KB` shared）、实际采用的同步协议、`rel_err` 及同窗口吞吐与计数器（如 `4096³` 表中各版本对比）成套保存，不可只摘录单项 TFLOP/s 或单个性能计数器。

<a id="sm120-pipeline-history-groups"></a>

## CooperativeGroup 的人数和 mbarrier 的数量分别怎样算

旧 4.4.2 说明中 Agent.Thread 的 size 是实际参与人数。每 stage 的 full/empty 各占一个 8 B mbarrier，两 stage 合计 32 B；16 套不重叠实例需 512 B，不等于 16 个实例共享同一槽。单 CTA 条件下 signaling thread 的 lane 选择用 lane-in-warp 与 cluster shape 比较，不能把全 CTA 只有 tidx=0 当作 API 的通用条件。

<a id="sm120-pipeline-history-three"></a>

## 三个放弃 warp specialization 的方案哪些实际可用

D-1 中所有 16 个 warp 同产同消，共享同一 PipelineTmaAsync；作者实际挂起，与后面一度写“可行”的说法冲突。D-2 每 warp 各用独立 pipe/storage 是未验证设计；D-3 在报告中已排除。不同 warp 的 elect_one、byte count/phase、consumer group、empty/full 计数都必须与各次 TMA 配对。不要以能构造对象替代完整设备运行。

<a id="sm120-pipeline-history-tested"></a>

## 验证过的 warp-specialized TMA 是否对短工作都更快

原可运行方案分生产 warp 做 acquire/发起对应 TMA、消费者等 barrier 后处理并 release。旧 GDN 的 8 KB tile、192 串行 chunk 例虽数值通过，1.1047→1.7119 ms、约慢55%；同步和分工开销可能盖过传输收益。相同形状的 cp.async 仍是有效对照。

<a id="sm120-pipeline-history-limits"></a>

## 独立融合量化接近 memcpy 上界时，下一试验应先回答什么

该窗旧 V0/V1/V2 被判在同规模 memcpy 实测上界附近（约91.9%）。若把量化真正融入 attention，可能直接消掉中间写回，与继续调整单独 kernel 的方案分界不同。可先固定新 shape、基线与实际编译/正确性，未实施方案继续标为计划。

<a id="sm120-source-gdn-cache"></a>

## T=1 时何种地址与等待顺序满足 V13 的 128 位 cp.async

V7 连续 2 个 FP32 只有 8 B，V8 的 4 个有 16 B。先核真实指针与行步长的 16 字节对齐，再对 from_dlpack 声明 assumed_align=16；切片偏移仍要单验。CopyG2SOp 的 GLOBAL 模式用 128 位 cp.async，commit 后做独立 Q/K/V 加载与 L2 norm，再 wait_group(0)、CTA barrier、shared→register。V9 的 64 位形式被该版本拒绝，V10 的手动 mbarrier 挂起，V11 标量 cg 却耗 637 µs，V12 遇 IR 索引约束。L1 旁路仍允许 L2 服务，不保证流量全来自 DRAM。

<a id="sm120-source-gdn-window"></a>

## GDN decode 在哪些 batch 与 FLA 相当

V13 在 B=32/64/128 报 122/246/491 µs，对照 FLA 为 120/247/494 µs；在 B=1/8 则为 55/54 对 29/30 µs。约 1040 GB/s 除以独立拷贝 1032 GB/s 可略超 100%，NCU 的 Speed-of-Light memory throughput 百分数用另一个分母，也不能代替具名 DRAM 指标。V14 抽象 CopyOp 未完成，V15 改 ht store 仍为 246 µs，V16 加倍 BV 为245 µs，V17 改归约为246 µs，V18 在向量提取后遇非法指令。改宿主启动或全量 TMA 是后续设想；该表只验收作者所列工况。

<a id="sm120-source-chunk-input"></a>

## chunk GDN 的三段工作和状态比较如何定义

B=1,T=6144,H=16,HV=32,K=V=128，BF16 输入与输出、FP32 累加与状态。基线每次执行 K0 的 Q/K 归一化与 KK、K_inv 的 Neumann inverse 与 gated QK、K1 的顺序 chunk 扫描并融合输出。directional 输入、output_final_state=True、同进程 FLA、无预处理缓存；输出和 final_state 分别核。V113 P50 0.5316 ms 对 FLA 约 0.804 ms，rel_err 0.009174309，state_rel_err 0.00399448。旧 V31 或无 final_state 的读数不能代替这个窗口。

<a id="sm120-source-chunk-feeders"></a>

## K1 的访存、活期与 Neumann 运算怎样配合

先将 t 外置减少跨 v 的 K/decay 活区，chunk-O 融入 K1 保留 acc_qS；BF16 的 128 位 cp.async 每组 8 元素，K=128 加 8 的 stride 保持行首对齐，使用 (B,H,T,K) 子视图。小 tile 的 TMA/warp-specialization 增加协议成本。M 与 GQK 成对 staging，V 也继续 staging。V19 用 LDSM 喂 MMA，随后四个 state fragment 驻寄存器，R2S/STSM 逐步替代标量 store，直接输出 32-bit 通过，原布局的 64/128-bit 未通过。V29 0.6859 ms，V30 改直接全局 V 虽正确却为 0.7200 ms。

<a id="sm120-source-chunk-reuse"></a>

## 何时可改乘法结合顺序、复用 B 并使用 Bx2

V31 将 Σ(K·decay)·v_new 改写为 ΣK·(decay·v_new)，保留状态累加与 FP32 参考检查，省掉 K-decay scratch；转置 sK 须匹配 transpose=True LDSM atom。V113 对同一 kk 的 K*S/Q*S 复用 sS 的 B，对四个 state 片段复用 sNK_A 的 B。T=6144 非尾用 Bx2，尾部/STATE_SPLIT 用独立 B4 launcher；把两种 atom 放入同一条件选择时 T=50000 出错。GLOBAL→STREAMING 的 rel_err=0.01662843 超过 0.01。

<a id="sm120-source-chunk-time"></a>

## 剩余延迟能从 NCU 和 nsys 分别读出什么

K1 的 256-block 网格、128 threads、72 regs/thread、30.46 KiB 动态 shared、0.78 waves/SM 配合串行 chunk 扫描。V122 计数窗 K0 的 DRAM 带宽约 908.50 GB/s，K1 的 L2 流量 1.62 GB、命中 91.32%、约 2.87 TB/s。NCU 重放时长不能代替严格 P50 或 nsys 的同次调用时长。TMA 后续 harness 在计时前因 misaligned address 失败且缺 final_state；为 M/GQK 改 L2 access window 的三个正确试验为 0.5737/0.5805/0.5759 ms，均慢于接受版本。更宽写回和跨 chunk 的前缀算法尚需另验。

<a id="sm120-source-gdn-decode"></a>

## T=1 的 GDN 为什么按 V 分给 warp

每 CTA 取 n、hv 和 V chunk，归一化 Q/K，状态乘 exp(g)，算 hk=stateᵀk 及 v_new=β(v−hk)，以 k⊗v_new 更新状态后输出 stateᵀq 和 ht。FP32 状态每次均读写。V3→V5 分 K 后寄存器降到 40、占用从 38% 升到 96%，但三次跨 warp shared 归约使时间达 409 µs。V6 按 V 分离使归约留在 warp 内，约 389 µs；V1/V2/V3 为 396/395/395 µs。

<a id="historic-quantitative-headings"></a>

## 不同试验的速度、百分比和资源如何回到同一次比较

原卡/版本限定。MoE 是 CUDA Graph 时长或 NCU 子窗；独立量化以 1099 GB/s D2D 为参考，读写比改变时可超过同一 memcpy 分母。D=256 的融合仍是计划，99 KB 是原例资源上限。

## 相关条目

[SM120 服务端计时和流水开销](../cuda-cpp/E50023-sm120-serving-and-pipeline-costs.md) · [GDN、KDA 的状态更新和写回](../cuda-cpp/E50009-recurrent-state-updates.md)
