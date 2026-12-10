# 从 PTX 的操作数和作用域查一次调用



<a id="operands"></a>

## 怎样核一条完整的拼写

先分 mnemonic、操作数类型、宽度、修饰符和地址空间。warp redux 的 f32 列 min/max；整数 add 是另一种形式。add.rn.f32x2 对两个 lane 分别加法。把可用的单精度变体改写成 max.f32x2，在四版测试的精确输入上均因类型被拒。

[同变体语义与不同测窗](../../microbench/nvidia/B300/warp-collectives.md#credux-max-f32)。31 cyc 依赖链、1.70–1.71 warp-inst/clk/SM 独立链；离线 CREDUX 不提供历史二进制的地址。

| 版本化原条目 | 操作、适用条件和证明范围 |
|---|---|
|

[从 MMA 形状、类型和参与者选变体](decoding-memory-and-matrix-forms.md#mma) · [普通访存的向量宽与 cache hint](decoding-memory-and-matrix-forms.md#memory)。

<a id="manual-data-movement-and-conversion-instructions-cp-async-bulk"></a> [cp-async-bulk](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk) | 线性 global→shared 用 complete_tx::bytes，shared→global 的 bulk group 由发起线程提交、等待。 |
| <a id="manual-data-movement-and-conversion-instructions-cp-async-bulk-tensor"></a> [cp-async-bulk-tensor](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk-tensor) | tensor map 的坐标、方向与 completion 配对；multicast mask 指各目的 CTA rank，目的 shared 偏移相同。 |
| <a id="manual-data-movement-and-conversion-instructions-cp-reduce-async-bulk"></a> [cp-reduce-async-bulk](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-reduce-async-bulk) | bulk copy 的变体会按 dtype 与 op 归约到目的区域；方向和适用类型查该语法行。 |
| <a id="manual-data-movement-and-conversion-instructions-cvt"></a> [cvt](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt) | 转换以 rounding、饱和和 pack 说明操作；区分 RN、RP 与 stochastic 及各自目标。 |
| <a id="manual-data-movement-and-conversion-instructions-discard"></a> [discard](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-discard) | discard.global.L2 指定地址范围与尺寸；无对应写回或 fence 保证可据此推断。 |
| <a id="manual-data-movement-and-conversion-instructions-st-async"></a> [st-async](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-st-async) | st.async 的 cluster shared 写向指定 mbarrier 完成记账，检查源目 CTA 及 phase。 |
| <a id="manual-floating-point-instructions-add"></a> [floating-point-instructions-add](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-add) | add.f32x2 对两个 FP32 lane 各自相加。 |
| <a id="manual-floating-point-instructions-fma"></a> [floating-point-instructions-fma](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-fma) | fma.rn.f32x2 对两个 lane 分别融合乘加，显式 rounding。 |
| <a id="manual-floating-point-instructions-max"></a> [floating-point-instructions-max](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-max) | max 支持所列 scalar/变体；实测 max.f32x2 四版 ptxas 均报类型错误。 |
| <a id="manual-floating-point-instructions-mul"></a> [floating-point-instructions-mul](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-mul) | mul.f32x2 两个 FP32 lane 各自相乘。 |
| <a id="manual-floating-point-instructions-sub"></a> [floating-point-instructions-sub](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-sub) | sub.f32x2 在本工具链可映射为输入取负的 FADD2。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-atom"></a> [atom](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-atom) | atom 返回旧值再作指定的原子读改写；空间/类型与 scope 匹配，red 没有相同返回合同。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-bar"></a> [bar](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-bar) | barrier.red 的 popc 对参与 CTA 线程的谓词计数；barrier 的编号、线程数和一致参与由语法限定。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-barrier-cluster"></a> [barrier-cluster](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-barrier-cluster) | cluster arrive 和 wait 在多个 CTA 间建立同步；单次 wait 不能替代匹配到达。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-query-cancel"></a> [clusterlaunchcontrol-query-cancel](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-query-cancel) | 从 try_cancel 响应读取取消是否成功，根据该结果取被取消的 CTA id。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-try-cancel"></a> [clusterlaunchcontrol-try-cancel](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-try-cancel) | try_cancel 尝试领取还未开始的 cluster 工作；写回响应并据 mbarrier 完成，不能预设每次成功。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-mbarrier-arrive"></a> [mbarrier-arrive](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-mbarrier-arrive) | arrive 作用在指定 barrier 的当前 phase，期望到达数与 transaction completion 独立记账。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-mbarrier-phase-completion"></a> [mbarrier-phase-completion](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-mbarrier-phase-completion) | phase 完成取决于 pending arrivals 与待完成 transaction；parity 随 phase 翻转。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-membar"></a> [membar](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-membar) | 对内存序和 scope 区分 CTA、cluster、GPU 或 system；fence 不能替代线程会合。 |
| <a id="manual-parallel-synchronization-and-communication-instructions-redux-sync"></a> [redux-sync](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-redux-sync) | warp 参与 mask 相同；f32 类型列 min/max，整数 add 是另一变体。 |
| <a id="manual-tcgen-async-sync-operations-commit"></a> [tcgen-async-sync-operations-commit](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen-async-sync-operations-commit) | commit 让 mbarrier 跟踪该 issuing thread 同组的先前异步 tcgen 操作。 |
| <a id="manual-tcgen05-data-path-layout-d"></a> [tcgen05-data-path-layout-d](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-data-path-layout-d) | M128、group1 时 D 的逻辑坐标由 TMEM 的 lane/列映射；不能把地址直接解释成普通二维 global buffer。 |
| <a id="manual-tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit"></a> [tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit) | TMEM 分配列数是 [32,512] 的 2 的幂，释放之前完成 D 的使用。group2 两侧按规范参与。 |
| <a id="manual-tcgen05-instructions-tcgen05-cp"></a> [tcgen05-instructions-tcgen05-cp](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-cp) | tcgen05.cp 使用 shared descriptor 与 TMEM 地址；按 shape 指定跨 datapath 的复制。 |
| <a id="manual-tcgen05-instructions-tcgen05-ld"></a> [tcgen05-instructions-tcgen05-ld](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-ld) | tcgen05.ld 将 TMEM 数据拉到 warp 寄存器；访问形状、repeat 和 pack 决定返回量。 |
| <a id="manual-tcgen05-instructions-tcgen05-shift"></a> [tcgen05-instructions-tcgen05-shift](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-shift) | 独立 shift 按 32-byte 单元下移 TMEM；与 MMA 融合 .ashift 有不同形参和发出指令。 |
| <a id="manual-tcgen05-instructions-tcgen05-wait"></a> [tcgen05-instructions-tcgen05-wait](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-wait) | 区分 wait::ld 与 wait::st；对空队列的独立探针不能替代真实有依赖 load/store。 |
| <a id="manual-tcgen05-instuction-desc-kind-tf32-f16-f8f6f4"></a> [tcgen05-instuction-desc-kind-tf32-f16-f8f6f4](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instuction-desc-kind-tf32-f16-f8f6f4) | descriptor 表 42 中 D dtype 使用 bits 4–5；同 mnemonic 下两个 D 表示须从位和读回一起判断。 |
| <a id="manual-tcgen05-issue-granularity"></a> [tcgen05-issue-granularity](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-issue-granularity) | MMA、资源申请/释放与 TMEM load/store 的发起主体不同；表 46 及安全/非安全双 CTA 释放顺序表 47–48。 |
| <a id="manual-tcgen05-kind-shapes"></a> [tcgen05-kind-shapes](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-kind-shapes) | kind、CTA group、MNK 与 scale size 要取同一形状表行；某一 tile K 不能当单条指令 K。 |
| <a id="manual-tcgen05-mma-instructions-mma"></a> [tcgen05-mma-instructions-mma](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) | base MMA 要分 SS/TS、blockscaled/non-blockscaled；.ashift 的 A 是 TMEM。 |
| <a id="manual-tcgen05-mma-instructions-mma-ws"></a> [tcgen05-mma-instructions-mma-ws](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma-ws) | warp-specialized 语法按 group::1、B collector 与 kind 选择；.ws.ashift 负控未通过。 |
| <a id="manual-tcgen05-mma-scale-valid-comb-detail"></a> [tcgen05-mma-scale-valid-comb-detail](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-scale-valid-comb-detail) | K96、block32 分别需 M×3 和 3×N 的 SFA/SFB；block16 分别是 M×6 和 6×N。 |
| <a id="manual-tcgen05-packing-formats-mat-d"></a> [tcgen05-packing-formats-mat-d](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-packing-formats-mat-d) | 16-bit D 元素可位于 32-bit TMEM word 的低半，内存中的 D packing 与 ALU 精度分开。 |
| <a id="manual-tcgen05-special-sync-operations-fence"></a> [tcgen05-special-sync-operations-fence](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-special-sync-operations-fence) | before_thread_sync/after_thread_sync 对应不同侧的排序，不能彼此替换或充当完整 barrier。 |
| <a id="manual-tcgen05-tensor-memory-ld-st-access-restrictions"></a> [tcgen05-tensor-memory-ld-st-access-restrictions](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-tensor-memory-ld-st-access-restrictions) | 同 warpgroup 内四个 warp 的可读 TMEM lanes 分别对应连续的 32 行范围。 |
| <a id="manual-tcgen05-tensor-memory-ld-st-packing-unpacking"></a> [tcgen05-tensor-memory-ld-st-packing-unpacking](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-tensor-memory-ld-st-packing-unpacking) | pack::16b 将两个 16-bit chunk 组合到返回的 32-bit 寄存器；查看 emitted LDTM 的修饰。 |
| <a id="manual-warp-level-matrix-instructions-ldmatrix"></a> [warp-level-matrix-instructions-ldmatrix](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-ldmatrix) | ldmatrix 以 warp 协作从 shared 装载寄存器片段，形状、x 数与 trans 决定映射。 |
| <a id="manual-warp-level-matrix-instructions-mma"></a> [warp-level-matrix-instructions-mma](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma) | mma.sync 的 shape、布局、dtype 和各 lane fragment 共同选变体。INT8/二值 warp MMA 不等于 tcgen05.kind::i8。 |
| <a id="manual-warp-level-matrix-instructions-movmatrix"></a> [warp-level-matrix-instructions-movmatrix](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-movmatrix) | movmatrix 在 warp 提供的寄存器片段之间作选定的矩阵变换。 |
| <a id="manual-warp-level-matrix-instructions-stmatrix"></a> [warp-level-matrix-instructions-stmatrix](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-stmatrix) | stmatrix 令 warp 按所选 shape/x 数将寄存器 tile 写入 shared。 |

<a id="memory"></a>

## 搬运完成后谁可以读取

线性 cp.async.bulk 从 global 到 shared 以 mbarrier complete_tx::bytes 跟踪完成。反向 shared 到 global 的 bulk group 用发起线程的 commit/wait。tensor 形式还要核 tensorMap、坐标、方向、目的 CTA rank 及 mask。

[PTX 合同](../../microbench/nvidia/B300/memory.md#multicast)。按 mask、CTA rank、目的 shared 偏移与完成机制核；原实测热循环另有其窗口。

[不同原工况](../../microbench/nvidia/B300/memory.md#local-peer-tma)。区分本地/peer、方向及单次/持续传输；具体速度在 A 原行。

<a id="synchronization"></a>

## 为什么 proxy fence 与 barrier 需要分别核

fence.proxy.tensormap::generic.release.gpu 处理 tensor-map 与 generic proxy 的排序，.gpu 给作用域。mbarrier phase 还要核 pending arrivals 与 transaction bytes 都满足，parity 属当前 phase；CTA/cluster 的线程会合需自己的参与约束。

[发起与完成](../../microbench/nvidia/B300/memory.md#tma-issue)。issue、commit、mbarrier 完成与可见性分层。

<a id="target"></a>

## API、PTX 规范和汇编器提供哪些保证

先核固定版 wrapper 的 ISA/arch guard，回同版规范看 target note，再核原 PTX 输入在特定 ptxas 目标上的成功或拒绝。目标字样、声明或离线对象单独出现时，记录其实际证据层级。

[返回 GPU Wiki 目录](../../README.md#by-problem)
