# E70005　DSL 的 MMA、布局与累加器

先按 SM 与精度选 mma atom 再 make_tiled_mma，partition_A/B 给当前参与线程或 warpgroup 的源坐标，make_fragment 创建匹配的寄存器或 TMEM 视图。SM90a GMMA SS/RS 与 SM100 的 SS/TS 有不同的数据源；使用指针类型正确仍需 descriptor 的 major、leading stride 和对齐正确。

适用条件为 CuTe DSL，具名 SM90/100/103/120 DSL atom 与 dtype/参与范围。

<a id="contract"></a>

## 输入和验证

首个 K tile 可按接口关闭旧累加，后续 tile 要累加到同一结果。待 commit/wait 或对应 mbarrier 完成再由 epilogue 读取。用只有第二个 K tile 非零的输入，可查出每轮误清零或错等 phase。

<a id="mma-call"></a>

## A/B fragment 怎样与累加器配对

从 tiled MMA 取得线程 slice，分别按 A、B、C 的布局分区，在相同的 K tile 上执行乘加。累加初值、操作数所在空间和最终转换由选定 atom 与调用者决定。

<a id="detail-3"></a>

换 K 分块时用两块输入分别产生 2 和 3 的点积，检查第二块接续已有结果得到 5；核对清零只发生在预期边界。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E70005-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。谓词中的变量沿用所列接口或特化的参数名。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

## 相关条目

[Blackwell MMA 的 tile 和数据来源](../cute-cpp/E60006-blackwell-mma-shapes-and-source.md) · [mma、wgmma、tcgen05 的寄存器与描述符](../ptx/E80005-matrix-mma-fragments-and-descriptors.md)
