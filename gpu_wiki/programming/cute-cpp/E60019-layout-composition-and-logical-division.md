# E60019　布局组合、乘积与逻辑除法

设内层 layout I 把坐标变成索引，composition(O,I) 给出 O(I(x)) 的物理偏移。logical_divide 把原坐标拆成 tile 内坐标与剩余 tile 编号；tile 形状相同但 stride 不同，映射出的物理偏移也会不同。

适用条件为 CuTe C++，CuTe 具名静态布局与步幅；用带洞或广播的人工坐标验映射。

<a id="contract"></a>

## 输入和验证

例如长度 8、步长 2 的一维布局，分成长度 4 的 tile，tile 内 t 与 tile 号 q 的地址为 2*(t+4q)。从 tile 1 的 t=0/3 读到 8/14；把这四项当内存连续便会读错。对广播/带洞布局先列逻辑输入→偏移，再判可写别名。

<a id="native-left-inverse"></a>

## left_inverse

<a id="native-right-inverse"></a>

布局代数的逆映射遵守各自的定义域；对 right_inverse，composition(layout,result) 在 result 的域上等价于相应紧致布局。带空洞或广播时不能据此假定任意物理偏移有唯一原坐标。先在实际 result 域内逐点复合，再检查是否为按逻辑坐标的连续映射。

<a id="detail-4"></a>

以二维 `(M, N)` 按 tiler `(TM, TN)` 划分为例，四种 divide 变体的区别在于**如何分组和展开 tile 内 mode 与剩余 tile 编号 mode**（后续选轴必须按对应返回 rank 索引）：

## flat_divide

将 tile 内维与余量维全部展平到顶层，形如 `(TM, TN, M/TM, N/TN)`；后续按位置选轴须核返回布局的实际 rank。

<a id="detail-5"></a>

## logical_divide

在每个原 mode 内部各自拆出 `(tile, rest)` 两层，形如 `((TM, M/TM), (TN, N/TN))`，原 layout 的线性映射仍参与坐标解码。

<a id="detail-6"></a>

## tiled_divide

保留合并后的 tile mode 在第 0 维，其余余量维逐一展开，形如 `((TM, TN), M/TM, N/TN)`；不可将其轴序直接当作 `flat_divide`。

<a id="detail-7"></a>

## zipped_divide

把全部 tile 内维打包为第 0 维、全部余量维打包为第 1 维，形如 `((TM, TN), (M/TM, N/TN))`，便于直接把两层分别交给 thread mapping 与 CTA/stage 调度（阶段或批次轴归属哪一层取决于实际 tiler）。

<a id="products"></a>

## logical_divide 与 logical_product

以紧凑一维 A=(4:1)、B=(2:1) 作 logical_product，可构造 tile 内 4 项与外层 2 份的 8 项紧凑域，偏移 a+4b。对相同 8 项重新按 4 划分，logical_divide 的域分成 (块内,块号)。组合布局时先代入内层的坐标映射。例如把内层步长改成 2、起点取 1，再经外层步长 3，局部坐标 0,1,2 对物理位置 3,9,15。

## 相关条目

[CuTe 逻辑坐标与地址跨度](E60002-tensor-layout-span-and-stride.md) · [tile、thread 切片与 copy atom](E60003-thread-partition-and-copy-atoms.md)
