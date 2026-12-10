# E60020　A/B/C 的布局、主序和每线程访问宽度

GMEM 的 row-major/column-major 由每个操作数的逻辑轴决定。在 (M,K,L) 视图中 stride (K,1,MK) 表示每行 K 连续，(1,M,MK) 则 M 连续。M=3、K=5、L=2 时分别为 (5,1,15) 和 (1,3,15)；单 batch 的具名 packed helper 将第三项置 0。

适用条件为 CuTe C++，按实际 copy/MMA 的操作数角色、target、元素和主序；访问单位明示。

<a id="contract"></a>

## 输入和验证

对 copy 原子分别查 SrcLayout、DstLayout 以及每线程元素数。FP16 的 8 元素访问是 16 B，指针和每次算出的起点都要对齐；MMA 的 B 可能从 transposed 或 interleaved view 读取，应从逻辑坐标与 stride 验每一侧。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60020-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="operand-major"></a>

## 两个操作数的 fragment 可以采取相反主序

mma_complex_tensor_op 的 SourceFragmentLayout 在 Operand::kA 下用 ColumnMajor，在 Operand::kB 下用 RowMajor。两个 fragment 占相同数量的寄存器仍会从相反方向恢复矩阵；分别追 A、B 的 lane 内索引，再同一热坐标核乘积。

<a id="type-selections"></a>

## 怎样从具名 atom 或 builder 读出 A/B 的布局

按完整 SM80 atom 查 Shape_MNK、ThrID 与 A/B/C 布局。SM100 的 1/2 CTA、SM103 ULTRA 与 Hopper 例 67/68 的 mainloop 模板位置另列。 在例 67 的 SM90 CollectiveMainloopWithBlockWiseScaling，第四、七个实参依次是 cute::tuple<LayoutA,LayoutSFA> 和 cute::tuple<LayoutB,LayoutSFB>。例 68 的分组 CollectiveMainloopWithGroupWiseScaling 在同一位置给出指针 tuple，每组可以有自己的 A/SFA 与 B/SFB 布局。SM80_16x8x16_F16F16F16F16_TN 则以 32 个线程消费 16×8×16，A 每 lane 8 个 half，B、C 每 lane 4 个。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60020-type-selections.tsv)

## 相关条目

[TensorOp 操作数的 shared 布局](E60010-shared-memory-tensor-swizzles.md) · [CuTe 逻辑坐标与地址跨度](E60002-tensor-layout-span-and-stride.md)
