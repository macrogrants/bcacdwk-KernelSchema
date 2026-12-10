# 从 PTX 的操作数和作用域查一次调用


<a id="operands"></a>

## 怎样核一条完整的拼写

先分 mnemonic、操作数类型、宽度、修饰符和地址空间。warp redux 的 f32 列 min/max；整数 add 是另一种形式。add.rn.f32x2 对两个 lane 分别加法。把可用的单精度变体改写成 max.f32x2，在四版测试的精确输入上均因类型被拒。

[同变体语义与不同测窗](../../microbench/nvidia/B300/warp-collectives.md#credux-max-f32)。31 cyc 依赖链、1.70–1.71 warp-inst/clk/SM 独立链；离线 CREDUX 不提供历史二进制的地址。

**data-movement-and-conversion-instructions-cp-async-bulk。** 线性 global→shared 用 complete_tx::bytes，shared→global 的 bulk group 由发起线程提交、等待。 [PTX ISA 9.1，9.7.9.25.4.1. Data Movement and Conversion Instructions: cp.async.bulk](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk)

**data-movement-and-conversion-instructions-cp-async-bulk-tensor。** tensor map 的坐标、方向与 completion 配对；multicast mask 指各目的 CTA rank，目的 shared 偏移相同。 [PTX ISA 9.1，9.7.9.27.1.2. Data Movement and Conversion Instructions: cp.async.bulk.tensor](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk-tensor)

**data-movement-and-conversion-instructions-cp-reduce-async-bulk。** bulk copy 的变体会按 dtype 与 op 归约到目的区域；方向和适用类型查该语法行。 [PTX ISA 9.1，9.7.9.25.4.2. Data Movement and Conversion Instructions: cp.reduce.async.bulk](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-reduce-async-bulk)

**data-movement-and-conversion-instructions-cvt。** 转换以 rounding、饱和和 pack 说明操作；区分 RN、RP 与 stochastic 及各自目标。 [PTX ISA 9.1，9.7.9.21. Data Movement and Conversion Instructions: cvt](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt)

**data-movement-and-conversion-instructions-discard。** discard.global.L2 指定地址范围与尺寸；无对应写回或 fence 保证可据此推断。 [PTX ISA 9.1，9.7.9.17. Data Movement and Conversion Instructions: discard](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-discard)

**data-movement-and-conversion-instructions-st-async。** st.async 的 cluster shared 写向指定 mbarrier 完成记账，检查源目 CTA 及 phase。 [PTX ISA 9.1，9.7.9.12. Data Movement and Conversion Instructions: st.async](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-st-async)

**floating-point-instructions-add。** add.f32x2 对两个 FP32 lane 各自相加。 [PTX ISA 9.1，9.7.3.3. Floating Point Instructions: add](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-add)

**floating-point-instructions-fma。** fma.rn.f32x2 对两个 lane 分别融合乘加，显式 rounding。 [PTX ISA 9.1，9.7.3.6. Floating Point Instructions: fma](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-fma)

**floating-point-instructions-max。** max 支持所列 scalar/变体；实测 max.f32x2 四版 ptxas 均报类型错误。 [PTX ISA 9.1，9.7.3.12. Floating Point Instructions: max](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-max)

**floating-point-instructions-mul。** mul.f32x2 两个 FP32 lane 各自相乘。 [PTX ISA 9.1，9.7.3.5. Floating Point Instructions: mul](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-mul)

**floating-point-instructions-sub。** sub.f32x2 在本工具链可映射为输入取负的 FADD2。 [PTX ISA 9.1，9.7.3.4. Floating Point Instructions: sub](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#floating-point-instructions-sub)

**parallel-synchronization-and-communication-instructions-atom。** atom 返回旧值再作指定的原子读改写；空间/类型与 scope 匹配，red 没有相同返回合同。 [PTX ISA 9.1，9.7.13.5. Parallel Synchronization and Communication Instructions: atom](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-atom)

**parallel-synchronization-and-communication-instructions-bar。** barrier.red 的 popc 对参与 CTA 线程的谓词计数；barrier 的编号、线程数和一致参与由语法限定。 [PTX ISA 9.1，9.7.13.1. Parallel Synchronization and Communication Instructions: bar , barrier](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-bar)

**parallel-synchronization-and-communication-instructions-barrier-cluster。** cluster arrive 和 wait 在多个 CTA 间建立同步；单次 wait 不能替代匹配到达。 [PTX ISA 9.1，9.7.13.3. Parallel Synchronization and Communication Instructions: barrier.cluster](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-barrier-cluster)

**parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-query-cancel。** 从 try_cancel 响应读取取消是否成功，根据该结果取被取消的 CTA id。 [PTX ISA 9.1，9.7.13.18. Parallel Synchronization and Communication Instructions: clusterlaunchcontrol.query_cancel](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-query-cancel)

**parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-try-cancel。** try_cancel 尝试领取还未开始的 cluster 工作；写回响应并据 mbarrier 完成，不能预设每次成功。 [PTX ISA 9.1，9.7.13.17. Parallel Synchronization and Communication Instructions: clusterlaunchcontrol.try_cancel](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-clusterlaunchcontrol-try-cancel)

**parallel-synchronization-and-communication-instructions-mbarrier-arrive。** arrive 作用在指定 barrier 的当前 phase，期望到达数与 transaction completion 独立记账。 [PTX ISA 9.1，9.7.13.15.13. Parallel Synchronization and Communication Instructions: mbarrier.arrive](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-mbarrier-arrive)

**parallel-synchronization-and-communication-instructions-mbarrier-phase-completion。** phase 完成取决于 pending arrivals 与待完成 transaction；parity 随 phase 翻转。 [PTX ISA 9.1，9.7.13.15.6. Phase Completion of the mbarrier object](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-mbarrier-phase-completion)

**parallel-synchronization-and-communication-instructions-membar。** 对内存序和 scope 区分 CTA、cluster、GPU 或 system；fence 不能替代线程会合。 [PTX ISA 9.1，9.7.13.4. Parallel Synchronization and Communication Instructions: membar / fence](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-membar)

**parallel-synchronization-and-communication-instructions-redux-sync。** warp 参与 mask 相同；f32 类型列 min/max，整数 add 是另一变体。 [PTX ISA 9.1，9.7.13.12. Parallel Synchronization and Communication Instructions: redux.sync](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-redux-sync)

**tcgen-async-sync-operations-commit。** commit 让 mbarrier 跟踪该 issuing thread 同组的先前异步 tcgen 操作。 [PTX ISA 9.1，9.7.16.12.1. TensorCore 5th Generation Instructions: tcgen05.commit](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen-async-sync-operations-commit)

**tcgen05-data-path-layout-d。** M128、group1 时 D 的逻辑坐标由 TMEM 的 lane/列映射；不能把地址直接解释成普通二维 global buffer。 [PTX ISA 9.1，9.7.16.10.5.4. Layout D (M = 128 + cta-group::1)](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-data-path-layout-d)

**tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit。** TMEM 分配列数是 [32,512] 的 2 的幂，释放之前完成 D 的使用。group2 两侧按规范参与。 [PTX ISA 9.1，9.7.16.7.1. Tensorcore 5th Generation Instructions: tcgen05.alloc , tcgen05.dealloc , tcgen05.relinquish_alloc_permit](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit)

**tcgen05-instructions-tcgen05-cp。** tcgen05.cp 使用 shared descriptor 与 TMEM 地址；按 shape 指定跨 datapath 的复制。 [PTX ISA 9.1，9.7.16.9.2. Tensorcore 5th Generation Instructions: tcgen05.cp](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-cp)

**tcgen05-instructions-tcgen05-ld。** tcgen05.ld 将 TMEM 数据拉到 warp 寄存器；访问形状、repeat 和 pack 决定返回量。 [PTX ISA 9.1，9.7.16.8.3. Tensorcore 5th Generation Instructions: tcgen05.ld](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-ld)

**tcgen05-instructions-tcgen05-shift。** 独立 shift 按 32-byte 单元下移 TMEM；与 MMA 融合 .ashift 有不同形参和发出指令。 [PTX ISA 9.1，9.7.16.9.3. Tensorcore 5th Generation Instructions: tcgen05.shift](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-shift)

**tcgen05-instructions-tcgen05-wait。** 区分 wait::ld 与 wait::st；对空队列的独立探针不能替代真实有依赖 load/store。 [PTX ISA 9.1，9.7.16.8.5. Tensorcore 5th Generation Instructions: tcgen05.wait](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-wait)

**tcgen05-instuction-desc-kind-tf32-f16-f8f6f4。** descriptor 表 42 中 D dtype 使用 bits 4–5；同 mnemonic 下两个 D 表示须从位和读回一起判断。 [PTX ISA 9.1，Table 42 Instruction descriptor format for .kind::tf32, .kind::f16, .kind::f8f6f4 and .kind::i8](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instuction-desc-kind-tf32-f16-f8f6f4)

**tcgen05-issue-granularity。** MMA、资源申请/释放与 TMEM load/store 的发起主体不同；表 46 及安全/非安全双 CTA 释放顺序表 47–48。 [PTX ISA 9.1，9.7.16.5. Issue Granularity](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-issue-granularity)

**tcgen05-kind-shapes。** kind、CTA group、MNK 与 scale size 要取同一形状表行；某一 tile K 不能当单条指令 K。 [PTX ISA 9.1，Table 39 Various combinations of .kind and shapes](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-kind-shapes)

**tcgen05-mma-instructions-mma。** base MMA 要分 SS/TS、blockscaled/non-blockscaled；.ashift 的 A 是 TMEM。 [PTX ISA 9.1，9.7.16.10.9.1. TensorCore 5th Generation Instructions: tcgen05.mma](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma)

**tcgen05-mma-instructions-mma-ws。** warp-specialized 语法按 group::1、B collector 与 kind 选择；.ws.ashift 负控未通过。 [PTX ISA 9.1，9.7.16.10.9.3. TensorCore 5th Generation Instructions: tcgen05.mma.ws](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma-ws)

**tcgen05-mma-scale-valid-comb-detail。** K96、block32 分别需 M×3 和 3×N 的 SFA/SFB；block16 分别是 M×6 和 6×N。 [PTX ISA 9.1，Table 57 Valid combinations of scale_vectorsize with types and MMA-Kind](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-mma-scale-valid-comb-detail)

**tcgen05-packing-formats-mat-d。** 16-bit D 元素可位于 32-bit TMEM word 的低半，内存中的 D packing 与 ALU 精度分开。 [PTX ISA 9.1，9.7.16.10.4.1. Packing format for matrix D in Tensor Memory](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-packing-formats-mat-d)

**tcgen05-special-sync-operations-fence。** before_thread_sync/after_thread_sync 对应不同侧的排序，不能彼此替换或充当完整 barrier。 [PTX ISA 9.1，9.7.16.11.1. TensorCore 5th Generation Instructions: tcgen05.fence](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-special-sync-operations-fence)

**tcgen05-tensor-memory-ld-st-access-restrictions。** 同 warpgroup 内四个 warp 的可读 TMEM lanes 分别对应连续的 32 行范围。 [PTX ISA 9.1，9.7.16.8.1. Access restrictions](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-tensor-memory-ld-st-access-restrictions)

**tcgen05-tensor-memory-ld-st-packing-unpacking。** pack::16b 将两个 16-bit chunk 组合到返回的 32-bit 寄存器；查看 emitted LDTM 的修饰。 [PTX ISA 9.1，9.7.16.8.2. Packing and Unpacking](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-tensor-memory-ld-st-packing-unpacking)

**warp-level-matrix-instructions-ldmatrix。** ldmatrix 以 warp 协作从 shared 装载寄存器片段，形状、x 数与 trans 决定映射。 [PTX ISA 9.1，9.7.14.5.15. Warp-level matrix load instruction: ldmatrix](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-ldmatrix)

**warp-level-matrix-instructions-mma。** mma.sync 的 shape、布局、dtype 和各 lane fragment 共同选变体。INT8/二值 warp MMA 不等于 tcgen05.kind::i8。 [PTX ISA 9.1，9.7.14.5.14. Multiply-and-Accumulate Instruction: mma](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma)

**warp-level-matrix-instructions-movmatrix。** movmatrix 在 warp 提供的寄存器片段之间作选定的矩阵变换。 [PTX ISA 9.1，9.7.14.5.17. Warp-level matrix transpose instruction: movmatrix](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-movmatrix)

**warp-level-matrix-instructions-stmatrix。** stmatrix 令 warp 按所选 shape/x 数将寄存器 tile 写入 shared。 [PTX ISA 9.1，9.7.14.5.16. Warp-level matrix store instruction: stmatrix](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-stmatrix)

[按架构、操作和条件进入专题分册](operand-and-synchronization-contracts-operands-guide.md)。


[归档 Doxygen 中的历史类型与约束](doxygen-historical-source-operands.md)。

[归档 CUTLASS 生成头 · 指令形式](archived-header-instruction-forms.md)。

<a id="memory"></a>

## 搬运完成后谁可以读取

线性 cp.async.bulk 从 global 到 shared 以 mbarrier complete_tx::bytes 跟踪完成。反向 shared 到 global 的 bulk group 用发起线程的 commit/wait。tensor 形式还要核 tensorMap、坐标、方向、目的 CTA rank 及 mask。

[PTX 合同](../../microbench/nvidia/B300/memory.md#multicast)。按 mask、CTA rank、目的 shared 偏移与完成机制核；原实测热循环另有其窗口。

[不同原工况](../../microbench/nvidia/B300/memory.md#local-peer-tma)。区分本地/peer、方向及单次/持续传输；具体速度在 A 原行。

[按架构、操作和条件进入专题分册](operand-and-synchronization-contracts-memory-guide.md)。


<a id="synchronization"></a>

## 为什么 proxy fence 与 barrier 需要分别核

fence.proxy.tensormap::generic.release.gpu 处理 tensor-map 与 generic proxy 的排序，.gpu 给作用域。mbarrier phase 还要核 pending arrivals 与 transaction bytes 都满足，parity 属当前 phase；CTA/cluster 的线程会合需自己的参与约束。

[发起与完成](../../microbench/nvidia/B300/memory.md#tma-issue)。issue、commit、mbarrier 完成与可见性分层。

[bar 指令的修饰与格式](bar-source-forms.md)。

[fence 指令的修饰与格式](fence-source-forms.md)。

[mbarrier 指令的修饰与格式（1）](mbarrier-source-forms-1.md)。

[mbarrier 指令的修饰与格式（2）](mbarrier-source-forms-2.md)。


<a id="target"></a>

## API、PTX 规范和汇编器提供哪些保证

先核固定版 wrapper 的 ISA/arch guard，回同版规范看 target note，再核原 PTX 输入在特定 ptxas 目标上的成功或拒绝。目标字样、声明或离线对象单独出现时，记录其实际证据层级。

[返回 GPU Wiki 目录](../../README.md#by-problem)
