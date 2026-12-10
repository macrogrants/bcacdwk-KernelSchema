# E80006　PTX 数值、位操作与 warp 集合指令

把 PTX 助记符的类型、舍入模式和打包次序一起保存。cvt.rn.satfinite 的饱和语义与普通 IEEE 溢出到 Inf 不同；两路窄化能同时改变数值与字内位置。给正负、可溢出值和一个中点，分别检查两个子字段。

适用条件为 PTX，PTX 语法、target 与 lane mask；SASS 另看同一 cubin。

<a id="contract"></a>

## 输入和验证

redux.sync、shfl.sync、vote.sync 的成员 mask 必须与执行集合相容；shfl 的源 lane 也须有效。逻辑掩码不同但活跃数相同可给不同结果。REDUX/CREDUX 的 SASS 还受整数/浮点与 target 影响，应在同一 cubin 中读取。

<a id="f8f6f4-accumulator"></a>

## 同一静态 opcode 能确定舍入吗

不能。非 blockscaled E4M3/E4M3 的 D 从 F16 改为 F32 时，descriptor 的 bits 4–5 改变，但两份目标对象的 `UTCQMMA` 拼写仍相同；检查 TMEM 读回还须结合 `LDTM` 或 `PACK16BIT`。例如先累加出 2048，再逐次 issue 加 1 共 32 次：FP16 在 2048 处步长（ULP）为 2、加 1 舍回 2048，FP32 累加则得到 2080；目前尚缺四 warp 的同机实测输出以作硬件对照。

<a id="detail-3"></a>

## 同为 32 位，addc、mul.hi、mul.wide 与 dp4a 分别返回什么

`add.cc`/`sub.cc` 更新 carry，`addc`/`subc` 消费 carry/borrow 用于多字运算。`mul.lo`/`hi` 截取乘积的低/高半，`mul.wide` 返回双倍宽度乘积，`mad` 再加上对应宽度的累加器。`div`/`rem` 按有/无符号模式解释；`popc`、`clz`、`brev`、`bfind` 做位统计或位重排。`dp4a` 对打包的 4 个字节求内积并累加到 32 位整数，`dp2a` 的 half/byte lane 取决于 `lo`/`hi` 与数据类型。浮点 `add`/`mul`/`fma` 另须核对舍入模式与 FTZ。

<a id="detail-4"></a>

## lop3 的 LUT 0x96、shf 与近似数学怎样验算

令 `a=0xf0`、`b=0xcc`、`c=0xaa`，按位异或得到 `0x96`，即三输入 XOR 的 `lop3` 真值表。`shl`/`shr` 区分有/无符号扩展，`shf` 拼接两个 32-bit 字移位，`wrap`/`clamp` 决定超范围移位行为。`ex2`、`lg2`、`rcp`、`sqrt` 等基础数学指令的精度取决于 `.approx`/`.rn` 与类型；`f16x2` 对两个打包 lane 独立计算。`selp` 按谓词选择，`slct` 按第三操作数符号选择，不可互换。

<a id="detail-5"></a>

## 向量 load/store、缓存修饰与 prmt 做什么

`v4.f32` 每 lane 载入 16 B，须同时满足寄存器个数、地址对齐和尾部边界；`v2` store 同理。`ca`/`cg`/`cs` 仅是缓存/逐出策略提示，`relaxed`/`acquire`/`release` 与 scope 约束内存可见性，二者相互独立。`mov` 搬运原位型；`prmt.b32` 按 selector 的 4 个 nibble 从两个 32 位源中挑选并重排 4 个字节。指令降级成几条 SASS 及真实延迟周期须以目标产物和实测时窗为准。

<a id="enum-operands"></a>

## 包装器接受的操作数枚举

按 [具名 wrapper、参数与允许值](E80006-wrapper-enums.tsv) 同时匹配函数名和 argument。只有该特化接受的值才可代入；例如目的空间、CTA group、kind 或 scope 是各自独立的约束。这里的 C++ 枚举集合不代替对应目标 ptxas 对整条指令的检查。

## 相关条目

[half、BF16 与窄格式的转换边界](../cuda-cpp/E50021-half-conversion-and-rounding.md) · [SASS 类别、估算吞吐与物理分母](../sass/E90003-instruction-classes-and-throughput-units.md)
