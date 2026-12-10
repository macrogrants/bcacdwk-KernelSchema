# E60013　布局、形状和访问的编译失败

实例化失败时取诊断中第一个涉及用户 shape、layout 或 dtype 的 static_assert，把类型展开为数字，再查它约束哪一层。典型反例是 size 相等但划分无法整除，或 A/B 分区 PIPE=3、2 而 policy=2。先修该层输入，随后才能验证更深的 collective。

适用条件为 CuTe C++，按固定实例和实际参与编译的分支，示例门禁独立。

<a id="contract"></a>

## 输入和验证

检目标宏、动态指针对齐、运行时 can_implement 与静态 trait 各是独立步骤。负向对照只改变一个轴，例如把 M128/N24 的 A 来源从 SS 改 TS 触发 N%16，再改 N32 过该几何谓词。

<a id="read-first-failing-predicate"></a>

## 第一条失败断言指向哪一层

先从第一条触发的断言取出实际特化、操作数和 mode，再对照输入。`CUTE_STATIC_ASSERT(expr)` 检查静态布尔条件；`CUTE_STATIC_ASSERT_V(expr)` 从表达式类型的静态常量取真值。只看模板错误最后一行常会看到上层 `GemmUniversalAdapter`，那里没有失败的尺寸。

<a id="detail-3"></a>

| 实际失败条件 | 可控对照与下一步 |
| --- | --- |
| CTA tile 必须被 warp tile 逐模整除 | 在同一 SM80 FP64 特化，用 `64×64` CTA 和 `32×32` warp 得 4 个 warp；改成同大小的两个 tile 只得 1 个，触发多 warp 门槛。详见[特化及反例](../cuda-cpp/E50018-cutlass-template-preconditions.md)。 |
| A 和 B 的流水级配对 | 固定同一 SM90 SS consumer，将 A、B 的第 3 个零基 mode 分别设为 3、2 会失败；两侧均设为 3 后仍须核对 producer 写槽与 consumer 读槽。详见[PIPE 与回收](E60003-thread-partition-and-copy-atoms.md#pipe)。 |
| shared、寄存器或 TMEM 的 operand 位置 | 从 RS/SS 与 atom 的 A、B 来源核对 iterator；同一标量 dtype 下不能把 shared 描述符当作 register fragment。详见[GMMA 操作数](E60005-hopper-gmma-operands.md#ss-rs)。 |
| 元素数、地址跨度与访问对齐 | `(2,3):(1,4)` 的 `size=6`、`cosize=10`；两个 6 元素视图若 stride 不同，不能凭线性大小判定分片兼容。详见[布局与分区](E60002-tensor-layout-span-and-stride.md#static-layout-counterexample)。 |

<a id="detail-4"></a>

SM80 头文件还区分两层预处理门槛：该修订在 CUDA 编译器 `major ≥ 11` 时声明 `CUTLASS_ARCH_MMA_SM80_SUPPORTED`，设备编译同时满足 `__CUDA_ARCH__ ≥ 800` 时才定义 `CUTLASS_ARCH_MMA_SM80_ENABLED`。因此测试登记可见、通过静态断言、实际为目标产出 MMA 指令三者须分别检查。

<a id="detail-5"></a>
<a id="template-diagnostics"></a>

## 第一条 static_assert 应该改输入还是换特化

保留诊断栈中的原特化与首个失败源行，先核地址空间、tile 整除、stage 轴或运行时类型配对（特别是 A/B 分片视图的对应 mode）；对比邻近案例时每次只改该门限的一个参数，再按实际 mainloop、epilogue 或 iterator 决定改输入还是换特化。[具名原生模板的失败条件](../cuda-cpp/E50018-cutlass-template-preconditions.md) · [按首个失败谓词选择可控反例](#read-first-failing-predicate)

## 相关条目

[CuTe 逻辑坐标与地址跨度](E60002-tensor-layout-span-and-stride.md) · [Blackwell MMA 的 tile 和数据来源](E60006-blackwell-mma-shapes-and-source.md)
