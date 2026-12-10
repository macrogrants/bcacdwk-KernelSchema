# CuTe C++ 的张量视图、atom 和流水



<a id="layout"></a>

## 同一 shape 换 stride 会改变什么

layout 把坐标映成地址，make_tensor 保留 engine 与 layout。用 cosize 对含 padding 的 backing store 计算所需偏移范围；广播 stride 可以映到同址。取局部 tile 后继续核逻辑坐标及边界谓词。

[带 padding 的 6 个元素为何需要 10 个存储位置](selecting-a-collective.md#layout)。

[同位宽不同 value_type 时能否直接合作搬运](partition-and-stage-checks.md#cooperative-copy)。

[带 padding 的 6 个元素为何需要 10 个存储位置](selecting-a-collective.md#layout)。

[L=1 时密排 stride 的第三项为何为 0](sparse-mma-and-stride-contracts.md#packed-stride)。

[从逻辑 tile 选到 copy/MMA 的实际线程 view](tile-and-thread-partition.md)。

[从嵌套坐标、blocked/raked product 和补布局重算偏移](coordinate-and-product-examples.md)。

[从嵌套坐标、blocked/raked product 和补布局重算偏移](coordinate-and-product-examples.md)。

<a id="atom"></a>

## 构造 atom 后哪些参数仍由 collective 决定

make_tiled_copy 或 make_tiled_mma 将原子动作嵌入 thread/value 布局。partition_S/D 或 fragment 的形状必须与选中 atom 匹配。Kernel schedule、cluster 和 epilogue 在 collective/builder 层继续约束，编译测试原名需用实际实例参数复读。

[Blackwell FMHA · 选 context、生成或反向路径](blackwell-fmha-paths.md)。

[由 GMMA 的 N 和精度推每 lane 的累加器](hopper-mma-operands.md#accumulator) · [SS 与 RS 的输入不能互换](hopper-mma-operands.md#ss-rs) · [SM80 的反例](hopper-mma-operands.md#warp-control)。

[从 epilogue 的共享存储判断 mainloop 的 stage 预算](selecting-a-collective.md#stages)。

[同为 M=128，N=24 为何在 SS 与 TS 下得到不同答案](blackwell-mma-shape-constraints.md)。

[从 epilogue 的共享存储判断 mainloop 的 stage 预算](selecting-a-collective.md#stages)。

[SM100 稀疏 metadata 地址与 SM120 寄存器 E 的区别](sparse-mma-and-stride-contracts.md#sparse-metadata)。

<a id="stages"></a>

## 同名 wait 由谁等待

warpgroup_wait、cp_async_wait、tma_store_wait 等待的队列不同。查实际发起和消费方、stage 号、phase 和 buffer 的复用时机；源码定义和实际硬件数据分别取证。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[为什么等元素数仍不满足 Hopper 的 MMA 分区](partition-and-stage-checks.md#matching-mnk) · [等长的 PIPE 之外还要等哪个 phase](partition-and-stage-checks.md#pipe)。
