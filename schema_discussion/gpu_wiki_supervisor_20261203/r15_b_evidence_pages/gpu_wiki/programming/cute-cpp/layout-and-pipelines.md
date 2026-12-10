# CuTe C++ 的张量视图、atom 和流水


<a id="layout"></a>

## 同一 shape 换 stride 会改变什么

layout 把坐标映成地址，make_tensor 保留 engine 与 layout。用 cosize 对含 padding 的 backing store 计算所需偏移范围；广播 stride 可以映到同址。取局部 tile 后继续核逻辑坐标及边界谓词。

[按架构、操作和条件进入专题分册](layout-and-pipelines-layout-guide.md)。


[接口的参数、形状和实际转调](library-api-shapes-layout.md)。

[PORTABLE api 的具名调用（1）](portable-api-reader-contracts-1.md)。

[PORTABLE api 的具名调用（2）](portable-api-reader-contracts-2.md)。

[PORTABLE api 的具名调用（3）](portable-api-reader-contracts-3.md)。

[PORTABLE api 的具名调用（4）](portable-api-reader-contracts-4.md)。

[PORTABLE api 的具名调用（5）](portable-api-reader-contracts-5.md)。

[PORTABLE api 的具名调用（6）](portable-api-reader-contracts-6.md)。

[PORTABLE api 的具名调用（7）](portable-api-reader-contracts-7.md)。

[PORTABLE api 的具名调用（8）](portable-api-reader-contracts-8.md)。

[PORTABLE api 的具名调用（9）](portable-api-reader-contracts-9.md)。

[PORTABLE api 的具名调用（10）](portable-api-reader-contracts-10.md)。

[PORTABLE api 的具名调用（11）](portable-api-reader-contracts-11.md)。

[PORTABLE api 的具名调用（12）](portable-api-reader-contracts-12.md)。

[PORTABLE api 的具名调用（13）](portable-api-reader-contracts-13.md)。

[PORTABLE api 的具名调用（14）](portable-api-reader-contracts-14.md)。

[PORTABLE api 的具名调用（15）](portable-api-reader-contracts-15.md)。

[PORTABLE api 的具名调用（16）](portable-api-reader-contracts-16.md)。

[PORTABLE api 的具名调用（17）](portable-api-reader-contracts-17.md)。

[PORTABLE api 的具名调用（18）](portable-api-reader-contracts-18.md)。

[PORTABLE api 的具名调用（19）](portable-api-reader-contracts-19.md)。

[SM100 api 的具名调用（1）](sm100-api-reader-contracts-1.md)。

[SM100 api 的具名调用（2）](sm100-api-reader-contracts-2.md)。

[SM100 api 的具名调用（3）](sm100-api-reader-contracts-3.md)。

[SM100 api 的具名调用（4）](sm100-api-reader-contracts-4.md)。

[SM100 api 的具名调用（5）](sm100-api-reader-contracts-5.md)。

[SM100 api 的具名调用（6）](sm100-api-reader-contracts-6.md)。

[SM100 api 的具名调用（7）](sm100-api-reader-contracts-7.md)。

[SM100 api 的具名调用（8）](sm100-api-reader-contracts-8.md)。

[SM100 api 的具名调用（9）](sm100-api-reader-contracts-9.md)。

[SM100 api 的具名调用（10）](sm100-api-reader-contracts-10.md)。

[SM100 api 的具名调用（11）](sm100-api-reader-contracts-11.md)。

[SM100 api 的具名调用（12）](sm100-api-reader-contracts-12.md)。

[SM100 api 的具名调用（13）](sm100-api-reader-contracts-13.md)。

[SM100 api 的具名调用（14）](sm100-api-reader-contracts-14.md)。

[SM100 api 的具名调用（15）](sm100-api-reader-contracts-15.md)。

[SM100 api 的具名调用（16）](sm100-api-reader-contracts-16.md)。

[SM100 api 的具名调用（17）](sm100-api-reader-contracts-17.md)。

[SM100 api 的具名调用（18）](sm100-api-reader-contracts-18.md)。

[SM100 api 的具名调用（19）](sm100-api-reader-contracts-19.md)。

[SM100 api 的具名调用（20）](sm100-api-reader-contracts-20.md)。

[SM100 api 的具名调用（21）](sm100-api-reader-contracts-21.md)。

[SM100 api 的具名调用（22）](sm100-api-reader-contracts-22.md)。

[BLACKWELL api 的具名调用（1）](blackwell-api-reader-contracts-1.md)。

[BLACKWELL api 的具名调用（2）](blackwell-api-reader-contracts-2.md)。

[BLACKWELL api 的具名调用（3）](blackwell-api-reader-contracts-3.md)。

[BLACKWELL api 的具名调用（4）](blackwell-api-reader-contracts-4.md)。

[BLACKWELL api 的具名调用（5）](blackwell-api-reader-contracts-5.md)。

[SM90 api 的具名调用（1）](sm90-api-reader-contracts-1.md)。

[SM90 api 的具名调用（2）](sm90-api-reader-contracts-2.md)。

[SM90 api 的具名调用（3）](sm90-api-reader-contracts-3.md)。

[SM90 api 的具名调用（4）](sm90-api-reader-contracts-4.md)。

[SM90 api 的具名调用（5）](sm90-api-reader-contracts-5.md)。

[SM90 api 的具名调用（6）](sm90-api-reader-contracts-6.md)。

[SM90 api 的具名调用（7）](sm90-api-reader-contracts-7.md)。

[SM90 api 的具名调用（8）](sm90-api-reader-contracts-8.md)。

[SM90 api 的具名调用（9）](sm90-api-reader-contracts-9.md)。

[SM90 api 的具名调用（10）](sm90-api-reader-contracts-10.md)。

[SM90 api 的具名调用（11）](sm90-api-reader-contracts-11.md)。

[SM90 api 的具名调用（12）](sm90-api-reader-contracts-12.md)。

[SM90 api 的具名调用（13）](sm90-api-reader-contracts-13.md)。

[SM90 api 的具名调用（14）](sm90-api-reader-contracts-14.md)。

[SM90 api 的具名调用（15）](sm90-api-reader-contracts-15.md)。

[SM90 api 的具名调用（16）](sm90-api-reader-contracts-16.md)。

[SM80 api 的具名调用（1）](sm80-api-reader-contracts-1.md)。

[SM80 api 的具名调用（2）](sm80-api-reader-contracts-2.md)。

[SM70 api 的具名调用（1）](sm70-api-reader-contracts-1.md)。

[SM70 api 的具名调用（2）](sm70-api-reader-contracts-2.md)。

[PORTABLE types 的具名调用](portable-types-reader-contracts.md)。

[SM90 types 的具名调用](sm90-types-reader-contracts.md)。

[HOPPER api 的具名调用（1）](hopper-api-reader-contracts-1.md)。

[HOPPER api 的具名调用（2）](hopper-api-reader-contracts-2.md)。

[HOPPER api 的具名调用（3）](hopper-api-reader-contracts-3.md)。

[HOPPER api 的具名调用（4）](hopper-api-reader-contracts-4.md)。

[HOPPER api 的具名调用（5）](hopper-api-reader-contracts-5.md)。

[HOPPER api 的具名调用（6）](hopper-api-reader-contracts-6.md)。

[HOPPER api 的具名调用（7）](hopper-api-reader-contracts-7.md)。

[SM103 api 的具名调用（1）](sm103-api-reader-contracts-1.md)。

[SM103 api 的具名调用（2）](sm103-api-reader-contracts-2.md)。

[SM120 api 的具名调用（1）](sm120-api-reader-contracts-1.md)。

[SM120 api 的具名调用（2）](sm120-api-reader-contracts-2.md)。

[SM120 api 的具名调用（3）](sm120-api-reader-contracts-3.md)。

[SM120 api 的具名调用（4）](sm120-api-reader-contracts-4.md)。

[SM120 api 的具名调用（5）](sm120-api-reader-contracts-5.md)。

[SM100 types 的具名调用](sm100-types-reader-contracts.md)。

[SM89 api 的具名调用](sm89-api-reader-contracts.md)。

<a id="atom"></a>

## 构造 atom 后哪些参数仍由 collective 决定

make_tiled_copy 或 make_tiled_mma 将原子动作嵌入 thread/value 布局。partition_S/D 或 fragment 的形状必须与选中 atom 匹配。Kernel schedule、cluster 和 epilogue 在 collective/builder 层继续约束，编译测试原名需用实际实例参数复读。

[按架构、操作和条件进入专题分册](layout-and-pipelines-atom-guide.md)。


[接口的参数、形状和实际转调](library-api-shapes-atom.md)。

[PORTABLE types 的具体条件](portable-types-additional-contracts.md)。

[SM120 types 的具体条件](sm120-types-additional-contracts.md)。

[PORTABLE api 的具体条件](portable-api-additional-contracts.md)。

[cutlass · 按真实参数检查库调用](cutlass-api-call-contracts.md)。

[例 77 的 forward、generation、backward 与 MLA 分支](blackwell-fmha-paths.md)。

<a id="stages"></a>

## 同名 wait 由谁等待

warpgroup_wait、cp_async_wait、tma_store_wait 等待的队列不同。查实际发起和消费方、stage 号、phase 和 buffer 的复用时机；源码定义和实际硬件数据分别取证。

[返回 GPU Wiki 目录](../../README.md#by-problem)

[接口的参数、形状和实际转调](library-api-shapes-stages.md)。
