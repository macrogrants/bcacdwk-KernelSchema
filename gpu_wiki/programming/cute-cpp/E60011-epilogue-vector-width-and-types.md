# E60011　epilogue 输出类型、存储宽度与数值语义

Epilogue 要区分 accumulator、ElementCompute、旧 C、D 各自的类型。典型 LinearCombination 在 compute 类型里算 α·acc+β·C，然后转换到 D。输出每次搬 kElementsPerAccess 个逻辑项，其字节对齐取决于 ElementOutput；尾块仍要屏蔽无效位置。

适用条件为 CuTe C++，按具体 epilogue/target，旧 C 可选时读写条件就地给出。

<a id="contract"></a>

## 输入和验证

把 α=0.5、β=1、acc=28、旧 C=1 代入得到 D=15；β=0 的支持路径可不读取 C。测试 bias/activation 时分别检查激活前 Aux 与最终 D，尤其是把负值经 ReLU 压到 0 时。

<a id="detail-2"></a>

## ping-pong 与 cooperative epilogue 的输出所属相同吗

ping-pong 的两个 consumer 组交替接不同输出，在前者 epilogue 时后者可算下一 tile；cooperative 可将同一输出沿 M 或线程分工拆开。epilogue tile 的选择要兼容线程片、shared 容量和写出方式。warp 级 ldmatrix/stmatrix 与四 warp WGMMA 的发起、形状及寄存器布局都不同，不能互相替代等待。

<a id="decide-fixtures"></a>
<a id="manual-gemm-api"></a>

## 2.x device GEMM 的 A/B 布局和 epilogue 怎样传递

按正式模板依次核对 A/B/C 元素与布局、accumulator、架构、CTA/warp/instruction tile，再核 epilogue 与实际传入的 `alpha`/`beta`；C 的布局不会自动决定 A/B 的访存布局。

<a id="stages"></a>

## 为什么改 epilogue 会改变可用的 mainloop stage 数

先建立 CollectiveEpilogue，再选 CollectiveMainloop。例 89 的 1SM 和 2SM 路径各把自己的 sizeof(CollectiveEpilogue::SharedStorage) 作为 StageCountAutoCarveout 的参数；编译器据此在剩余共享空间内选 mainloop 级数。不能在换融合回写、C/D 元素或 cluster 后强行复用旧深度。一个仅作预算的例子：若可分配 96 KiB，每级需要 20 KiB，epilogue 从 16 KiB 增为 36 KiB，忽略对齐/屏障的上界由 4 级降为 3 级。实际 builder 还要计内部布局、屏障和其他存储。

<a id="independent-stage-depths"></a>

## 改 tile N 时，A/B、scale、scheduler 和 accumulator 各有几级

SM103 auto builder 先扣内核控制对象和 epilogue 占用，从剩余字节取能放下的完整 A/B+SF 级数，再用余量增加只容纳 scale 和它自己的 pipeline 的级数。指针数组路径额外为 A、B、SFA、SFB 预留四份 TMA descriptor。scheduler 为三级，MMA_N=256 时 accumulator 为一级，其他支持的 N 为两级。

<a id="detail-7"></a>

| 表示 / vector | 布局 / tile N | A/B | scale | scheduler | accumulator |
| --- | --- | --- | --- | --- | --- |
| static-VS32 | 普通 / 128 | 6 | 11 | 3 | 2 |
| static-VS32 | 普通 / 256 | 4 | 7 | 3 | 1 |
| static-VS32 | 指针数组 / 128 | 6 | 11 | 3 | 2 |
| dynamic-VS16 | 普通 / 128 | 6 | 11 | 3 | 2 |
| dynamic-VS16 | 普通 / 256 | 4 | 7 | 3 | 1 |
| dynamic-VS16 | 指针数组 / 128 | 6 | 11 | 3 | 2 |

<a id="detail-8"></a>

## 切换 epilogue 时哪些 GEMM 层需要改

3.x 将 device adapter、组织 tile/warp 的 kernel、mainloop 和 epilogue collective、tiled MMA/copy 与硬件 atom 分层。kernel 调度 cluster tile，collective 遍历 K tile，tiled operation 展开 MMA/copy 的线程和值。换写回通常先改 epilogue 并重新核 shared carveout；底层 atom 或目标改变才需重新选相应 mainloop。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60011-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## OutputTileOptimalThreadMap 的 shape、count 与访问参数

Shape_ 与 Count_ 分别描述 tile 形状和重复次数。随后三个模板位置为线程数、每线程一次访问的元素数、元素位数。 用 simt_128x128x8_32x64x1 检验：Shape_ 为 OutputTileShape<128,1,4,4,1>，Count_ 为 OutputTileShape<1,4,2,1,8>，256 线程，int 的 32 位访问一次取 1 个元素。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60011-type-selections.tsv)

## 相关条目

[CUTLASS epilogue builder 与融合回调](E60021-epilogue-builder-and-fusion.md) · [比较器、原位输出和浮点容差](../cuda-cpp/E50022-numeric-oracles-and-observable-outputs.md)
