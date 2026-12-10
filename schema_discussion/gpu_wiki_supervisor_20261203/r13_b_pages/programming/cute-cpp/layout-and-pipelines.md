# CuTe C++ 的张量视图、atom 和流水

H5 编排读稿。内部合同与 ATH 正式接口材料沿用原受众。

<a id="layout"></a>

## 同一 shape 换 stride 会改变什么

layout 把坐标映成地址，make_tensor 保留 engine 与 layout。用 cosize 对含 padding 的 backing store 计算所需偏移范围；广播 stride 可以映到同址。取局部 tile 后继续核逻辑坐标及边界谓词。

<a id="atom"></a>

## 构造 atom 后哪些参数仍由 collective 决定

make_tiled_copy 或 make_tiled_mma 将原子动作嵌入 thread/value 布局。partition_S/D 或 fragment 的形状必须与选中 atom 匹配。Kernel schedule、cluster 和 epilogue 在 collective/builder 层继续约束，编译测试原名需用实际实例参数复读。

<a id="stages"></a>

## 同名 wait 由谁等待

warpgroup_wait、cp_async_wait、tma_store_wait 等待的队列不同。查实际发起和消费方、stage 号、phase 和 buffer 的复用时机；源码定义和实际硬件数据分别取证。

编辑原证索引。[r11_a_source_facts.tsv.gz](../../../r11_a_source_facts.tsv.gz) · [r03_b_sm103_tests.tsv](../../../r03_b_sm103_tests.tsv)
