# E60002　CuTe 逻辑坐标与地址跨度

CuTe 的 layout 把逻辑坐标映到元素偏移，shape=(2,3)、stride=(1,4) 的 (i,j) 映为 i+4j。六个地址 0、1、4、5、8、9，所以 size=6，cosize=10。若缓冲有六项，有效偏移为 0…5，最后一列 (0,2)、(1,2) 的 8、9 越界。以字节分配还要乘元素宽度。

适用条件为 CuTe C++，按固定 shape/stride 和地址单位；含广播与非连续 view。

<a id="contract"></a>

## 输入和验证

令第二步长为 0，多个逻辑列会指向同一存储；可用于广播读取，写入时需考虑覆盖或竞争。slice、compose、coalesce 等采用同一映射原则，构造 view 本身不发出 copy。

<a id="cpp-composition"></a>

## 什么时候可以合并 mode 或复合布局

composition 把内布局给出的坐标/索引继续映到外布局；coalesce 可在保持地址映射的条件下合并 mode。变换后按逻辑坐标逐个核对偏移。

<a id="detail-3"></a>

(2,3):(1,2) 的六个点可作为连续一维访问，stride=(1,4) 的空洞使同样的合并不再成立。

<a id="detail-4"></a>

先区分逻辑坐标、被选中的 tile 及真实偏移。以下把原教程各格变成可以代入新坐标检查的公式；公式仅对明列的原 shape 与 stride 有效。

<a id="nested"></a>

## 一维索引 9 在嵌套 shape (3,(2,3)) 中是什么坐标

CuTe 的 colex 次序先使最内所选 mode 的低位坐标变化。对原例 i∈[0,17]，二维写成 (i mod 3, ⌊i/3⌋)，自然坐标为 (i mod 3, (⌊i/3⌋ mod 2, ⌊i/6⌋))。i=9 给 (0,3) 及 (0,(1,1))；i=17 给 (2,5) 及 (2,(1,2))。这一步只转换逻辑坐标。最终物理偏移还要按对应 stride 作内积，不能默认它就是 i。

<a id="basis"></a>

## TMA 的 E<0,1> 为什么显示为 1@1@0

E<> 是标量 1；E<0>、E<1> 分别选当前 tuple 的第 0、1 个方向。嵌套时 E<a,b> 先到外层 a 再到内层 b，打印从基向量的内层往外写成 1@b@a。例如 E<0,1> 令第 0 个子 tuple 内的第 1 项为 1，显示 1@1@0；E<1,0> 则为 1@0@1。这样的 stride 表达 TMA 坐标如何随逻辑索引改变，不能把它当作普通 byte stride。

<a id="static-layout-counterexample"></a>

## 仅改变 stride，哪条断言会失效

把下面的代码保存为 `layout.cu`。CuTe 在编译时同时检查逻辑点数、存储跨度与最后一项的偏移。

```cpp
#include <cute/layout.hpp>

constexpr auto layout = cute::make_layout(
    cute::make_shape(cute::Int<2>{}, cute::Int<3>{}),
    cute::make_stride(cute::Int<1>{}, cute::Int<4>{}));
static_assert(cute::size(layout) == 6);
static_assert(cute::cosize(layout) == 10);
static_assert(layout(1, 2) == 9);
```

在支持 C++17 的 CUDA Toolkit 中，将 `CUTLASS_ROOT` 设为含 `include/cute/layout.hpp` 的 CUTLASS 源码目录，编译宿主断言即可。此例用 CUTLASS e8ecfad7 的头和 nvcc 13.1.115 验证。

```sh
nvcc -std=c++17 -I"$CUTLASS_ROOT/include" -c layout.cu -o layout.o
```

只把第二个 stride 改为 2，地址变成 0…5。第一条断言仍成立，后两条分别得到 6、5，编译器报告断言失败。

<a id="detail-8"></a>

若编译期布局断言失败，先在诊断中找出第一个报错的文件与模板特化，核对实参后再查[本页准入与分支表](#predicates)或[编译期布局谓词排查](E60013-compile-time-layout-predicates.md#read-first-failing-predicate)；同名类型在不同代的 producer/consumer 或迭代器中含义可能不同。

<a id="cpp-layout-size"></a>

## size 的 mode、地址跨度与参数顺序怎么配

`size<mode>` 读取指定维的长度（嵌套路径按层取）；对上例 `(2,3):(1,4)`，`size<0>=2`、`size<1>=3`、`size=6`、`cosize=10`。

<a id="cpp-coordinate"></a>
<a id="detail-11"></a>

`make_shape` 构造有序的 extent 元组，`make_stride` 指定对应 mode 的元素步长，`make_layout` 按相同嵌套层次配对二者。同一 `(M,N)` 下，`stride=(N,1)` 使 N 轴连续，`(1,M)` 使 M 轴连续；沿 K 轴广播 scale 则用零 stride 复用同一地址。

<a id="layout"></a>

## 同一 shape 换 stride 会改变什么

`make_tensor` 将存储 engine 与 layout 组合成 view，本身不触发数据搬运。换 stride 会直接改变内存连续轴、是否广播以及 `cosize`（带 padding 时须按 `cosize` 算底层跨度）；切出局部 tile 后仍需用逻辑坐标与边界谓词约束访问。

<a id="manual-02-layout-algebra"></a>

## coalesce 后能否保持同一线性访问次序

能。例如 `(2,3):(1,2)` 覆盖连续偏移 `0…5`，可合并为长度 6 的单 mode；`composition` 将内映射结果交给外映射，`divide` 与 `product` 则进一步重组 tile 层级。

<a id="manual-layout"></a>

## ld、逻辑坐标和实际地址怎样区分

row-major 的偏移为 `row×ld + col`，column-major 相反。两张同为 `2×3` 的视图若 `ld` 不同，逻辑元素数相同，但跨度与末元素地址不同。

<a id="detail-15"></a>

## Layout 与递归 IntTuple 分别描述什么

`Layout` 的 shape 与 stride 均为递归整数元组，通过坐标与 stride 的内积求偏移；整数、单元素 tuple 与多 mode 嵌套的结构在变换中保持对应。`Int<N>`、`C<Value>` 参与编译期静态传播，`int`/`size_t` 来自运行时。CuTe C++ 与 DSL 概念相通，具体 API 与版本边界须分别核对。

<a id="detail-16"></a>

## 哪些 adjacent modes 能 coalesce

静态 unit extent（长度为 1）可直接消去；若后一 mode 的 stride 等于前一 mode 的 `extent × stride`，两项可合并相乘，否则保留。例如 `(2,(1,6)):(1,(6,2))` 合并为 `12:1`。提供 profile 时仅在指定 mode 内合并，且对所有输入坐标保持原有线性偏移映射。

<a id="detail-17"></a>

## composition 如何把 B 的 stride 变成 A 中的步长

`A∘B` 在坐标 `c` 处求值 `A(B(c))`。例中 `A=(6,2):(8,2)`：对 `B` 的 `4:3` 支路得 `(2,2):(24,2)`（偏移序列 `0, 24, 2, 26`）；对 `3:1` 支路得 `(3,1):(8,2)`（偏移序列 `0, 8, 16`）。多 mode 分解通过逐次整除与取余调整 `A` 的 extent（如 `(6,2)/2=(3,2)`、`(3,6,2,8)/72=(1,1,1,4)`，按长度 3 或 16 裁取为 `(3,1)` 与 `(1,2,2,4)`），能否保持为合法 layout 取决于整除条件，且 `A` 与 `B` 不可交换。

<a id="detail-18"></a>

## 用 Python 枚举带空洞与紧凑两种 stride 的偏移

对上文 `(2,3)` 布局，用 Python 标准库即可对比 `stride=(1,4)` 与 `(1,2)` 的可达偏移、逻辑点数与存储跨度：

<a id="detail-19"></a>

```sh
python3 - <<'PYTHON'
for step in (4, 2):
    offsets = [i + step*j for j in range(3) for i in range(2)]
    print(offsets, "size", len(offsets), "span", max(offsets) + 1)
PYTHON
```

两行依次输出 `[0, 1, 4, 5, 8, 9] size 6 span 10` 与 `[0, 1, 2, 3, 4, 5] size 6 span 6`。

<a id="detail-20"></a>

对 group、分区和 swizzle 后的 view 仍须按最终映射核对可达偏移。元素总数相同并不能证明地址空间、dtype、`CopyAtom` 与访问间隔全部匹配。[CuTe DSL 中元素数相同而分片不匹配的例子](../cute-dsl/E70003-async-copy-and-pipeline-completion.md#partition)

<a id="detail-21"></a>

## 相同 ConvProblemShape 别名内 A/B/C 对应哪三个卷积张量

`DispatchPolicy::ConvOp` 与 `NumSpatialDimensions` 进入 `ConvProblemShape` 后会同步重排 shape 与 stride。记 `X` 为输入激活、`W` 为滤波器、`Y` 为正向输出，则 `fprop` 的 A/B/C 为 `X/W/Y`，`dgrad` 为 `Y/W/X`，`wgrad` 为 `Y/X/W`；测试体先构造 `ConvUniversal`，再构造 device adapter。

<a id="detail-22"></a>

在该版本头文件中用 `nvcc 13.1.115` 编译宿主探针，输入 `X=(2,5,7,3)`、`W=(11,3,2,3)`、`Y=(2,3,6,11)` 并直接调用各 op 的 `get_shape_A/B/C`，得到下表隐式 GEMM 嵌套形状（`wgrad` 的 A 将输出空间与 batch 合并为 `2×3×6=36`）：

<a id="detail-23"></a>

| ConvOp | A | B | C |
| --- | --- | --- | --- |
| fprop | ((7,5,2),3) | (11,(3,2,3)) | ((6,3,2),11) |
| dgrad | ((6,3,2),11) | (3,(11,2,3)) | ((7,5,2),3) |
| wgrad | (11,36) | (3,(7,5,2)) | (11,(3,2,3)) |

<a id="layout-view"></a>

## 何时只是换看法，何时才真的搬数据

构造 `Layout`、`make_tensor`、切片与重排都只是在已有存储上建立 view，不会把数据从 global 搬到 shared；分配 register fragment 或显式调用 copy 才会占新存储或搬运数据。若将 view `recast` 到更宽元素，还须核对起点物理对齐与完整分组，不能仅凭逻辑元素数整除就发向量读。[编译验证 size=6、cosize=10](#static-layout-counterexample)

常用原语速查：

<a id="detail-25"></a>
- **`cosize`**：求布局的 codomain footprint；带空洞的非负 stride 下等于最大偏移加 1，换算字节仍须乘底层元素宽度。

<a id="detail-26"></a>
- **`make_identity_tensor`**：生成返回逻辑坐标的虚拟 tensor（不装数据），按与数据相同的 tile/partition 切分后用于尾部 predication。

<a id="detail-27"></a>
- **`make_stride`**：为各逻辑 mode 指定元素步长（单位随 tensor engine）；步长 0 表示该轴广播复用同一地址。

<a id="detail-28"></a>
- **`make_tma_copy`**：依据 copy op、GMEM tensor、SMEM layout、tiler 与多播规模构造 TMA 对象；实际发起传输、指定 barrier 与等待完成均在后续调用发生。

<a id="detail-29"></a>
- **`size`**：返回逻辑元素总数（`size<mode>` 取对应 mode），不是带 padding 存储的字节数。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60002-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## 矩阵主序与 GMMA 描述符如何解释坐标

同样的二维坐标 (r,c)，CUTLASS RowMajor 取 r·ld+c，ColumnMajor 取 c·ld+r。CuTe 的 GMMA 描述符另用零线程步长表示同一个描述符由 128 个线程共享。[矩阵主序与 GMMA 的布局定义](E60002-type-selections.tsv) 给出各自的地址单位、主体和公式。

<a id="legacy-capacity-and-print"></a>

## RowMajor 的尾部空槽与 dump 打印的索引


CUTLASS `e8ecfad7` 例 03 的 legacy RowMajor 取地址 `row×ld+col`，容量按 `rows×ld`。以 2×3、ld=5 输入，实际偏移依次为 0、1、2 和 5、6、7。运行布局显示器，两个 5 槽显示行均有三坐标、两空格。六个元素的最后地址是 7，从起点覆盖这些地址最少用 8 项；此类 capacity 算作 10 项，包含末行尾部的两个槽。其 verify() 直接返回 true。空格表示未登记的地址，不能据此证明映射无重叠或每行满足宽访问对齐。

例 02 的 `dump_fragment(f,1,16,8)` 每 CTA 选线性 tid=0，沿 `i<16` 步长 8，只显示 frag[0]、frag[8]。N 和 M 参数分别限定打印的线程数与元素索引上界，0 各自表示全部。shared 打印按 **128 B 显示行** 分组；64×32 项 FP16 共 4,096 B、32 行，每行 64 项，步长 8 每行取 8 项，共 256 项。格式 `%.0f` 会舍去小数。该 dump 内部有 CTA 同步，所有参与线程进入同一调用，由函数内部挑选打印线程。这里的布局显示经过宿主执行，fragment 与 shared 的输出量由设备函数循环界限推算。[线程片段映射](E60003-thread-partition-and-copy-atoms.md#contract)

## 相关条目

[布局组合、乘积与逻辑除法](E60019-layout-composition-and-logical-division.md) · [A/B/C 的布局、主序和每线程访问宽度](E60020-mma-operand-layout-and-access-width.md)
