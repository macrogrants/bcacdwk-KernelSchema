# CuTe 分区 · M/N/K、stage、访问器和数据类型怎样配对

从实际 producer/consumer 的两个视图读 mode 的角色。相同的 C++ 表达式在不同算法里可能指不同语义，因此这里以限定的 SM90 collective、warp iterator 或 cooperative_copy 为单位。

<a id="matching-mnk"></a>

### 在 Hopper 的分区断言中，哪两轴必须等长

SS 的主循环在 warpgroup 的 MMA 分区中把 A 写成 (MMA, MMA_M, MMA_K, PIPE)，B 对应 (MMA, MMA_N, MMA_K, PIPE)。accumulator 的 M 对 A 的第 1 轴，N 对 B 的第 1 轴；两边的第 2 轴都是本次规约的 K。保持 A/B 的总元素数相同并不保证这些逐轴条件成立。例如把 A 的 M 分片从 2 个子块减到 1 个，同时加倍 K，逻辑总数可不变，accumulator 的 M 和 B 的 K 两项检查都会暴露问题。RS 还需把 A 从 shared 重切为寄存器输入，检查 source/destination 对应的 CPY_M 与 CPY_K。[SS 的四个分区 mode](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L445-L469) · [RS 的 A 重切与 MMA_M、MMA_N、K](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L554-L578)

<a id="pipe"></a>

### 两个张量的 PIPE 一样大就能安全重用 stage 吗

A/B 分片的第 3 轴是 PIPE，这里的大小必须相同，因为 consumer 用同一 read_stage 为这次 GMMA 选两侧数据。政策指定的 stage 数还要与各自未分区的 shared view 一致。形状相符后，再检查 producer 复用 buffer 前是否等到了空槽；consumer 必须等当前 phase 的满屏障，使用完成后再 release。改变流水深度除了改变索引模数，也会改变共享存储与潜在驻留。[array SS 特化中同一问题的反例](../cuda-cpp/target-selection.md#sm90-ss-pipe) · [在 RS 特化中的配对检查](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L563-L581)

<a id="iterator"></a>

### 为什么把 C 当作 multiplicand 或把 OpDelta 改成 2 会失败

在本头的 warp 级 MmaTensorOpMultiplicandTileIterator 中，kOperand 是 A/B 的选择器。该 iterator 专为乘数访问设计，C 的累加布局应用相应的 accumulator 访问器。以 32-lane、64 位 congruous 特化为例，K 分区和 LDSM 的基本 tile 决定连续/跨步维须整分；它还明确要求 kOpDelta==1，后者的单位是 MMA operation 间隔。仅想选择另一个输入 tile 时不能把 OpDelta 改为 2 应付坐标误差，应该从原 iterator 支持的 tile offset 进入。[具体特化、A/B 与 LDSM 几何](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L99-L165) · [迭代步长的静态门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L165-L197)

<a id="cooperative-copy"></a>

### 合作搬运能顺便做类型转换吗

在固定版 cooperative_copy 的通路，源和目的 value_type 必须相同，两个引擎各自要位于 global 或 shared。就算两个元素都是 16 位，half 与 BF16 也不是相同类型；cast 指针并不能替数据做数值转换。函数随后依据两端布局与线程数选共同可向量化宽度。若目标是改变元素表示，显式选数值转换步骤后再安排分片，不能只改一个 D tensor 的别名。[两端类型和存储空间的实际检查](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_copy.hpp#L115-L156)

[返回CuTe 分区 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)

<a id="rank-and-space"></a>

### 对二维/三维 GEMM，可以只比较 tensor 的逻辑总大小吗

CuTe 的二维寄存器 GEMM 将 A 解释为 (M,K)，B 为 (N,K)，C/D 为 (M,N)。例如 A=(2,3)、B=(4,3)、C/D=(2,4) 满足几何；把同样 12 个 B 元素标为 (3,4) 同时破坏 N、K 对应。单个 MMA value mode 放在最前面时，同样的逻辑量改由 A=(V,M,K)、B=(V,N,K)、C/D=(V,M,N) 表示；这时 K 是 mode 2，不能机械沿用二维的 mode 1。固定头有分别要求 rmem 的重载，另有不同存储组合的专用路径；逻辑形状正确不能替代源/目的存储类型核对。实参是一个 rank-2 的嵌套 shape 时，外部 mode 数也不同于全部元素数。[二维/向量外积和各轴约束](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L203-L251) · [带 V mode 的三维分片](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/gemm.hpp#L394-L414)

<a id="in-flight"></a>

### 异步 MMA 可以积压到所有缓冲都未释放吗

固定 Hopper TMA/GMMA 的有些主循环会在若干 MMA 尚在飞时归还已经安全的 stage。源码明确要求 0 ≤ K_PIPE_MMAS < K_PIPE_MAX，即允许零个尚在飞的组，但不能让计数等于 ring 的总容量。设 K_PIPE_MAX=3，这项检查接受 0、1、2，拒绝 3。究竟何时可以把对应 buffer 交回 producer，要按 release 对应的 MMA group 与阶段顺序核，不能把该上限误作 kernel 总迭代次数。[预取示例的在飞上限与 buffer 归还](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L768-L790)

<a id="operator-tags"></a>

### SM89 FP8 的操作标签在何处被拒绝

该版 SM89 FP8 MMA 头的具名特化要求 Operator_ 恰为 OpMultiplyAdd 或 OpMultiplyAddFastAccum。两个都是允许的编译选项；表明有 fast-accum 特化并不承诺相同数值误差或在当前设备更快。给自定义标签、数量与数据类型均未变，仍会因不满足这个类型谓词而失败。要评估累加质量，固定输入对照 reference；要判断提速再记录实际 kernel。[FP8 的确切可选操作类](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm89.h#L106-L144)

<a id="fallback"></a>

### 为什么错误信息落在一个看似永远为假的模板中

当 generic CollectiveBuilder 没有匹配到专用构造分支时，依赖模板参数的 false 会在实例化所选 primary 时触发。它用于暴露不支持的组合；不能把该不成立的布尔字面转写成任何具体卡型的硬件数值。先核 ArchTag、opcode class、元素/scale、布局/对齐、MMA tile 和 schedule，按最先不匹配的一项缩小问题。conv builder 另在 A 类型前携带 conv::Operator，不能按 GEMM 参数序号解卷积。[卷积 primary 的参数顺序和拒绝](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/collective_builder.hpp#L67-L99) · [回写 builder 的独立签名](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/collective_builder.hpp#L72-L102)
