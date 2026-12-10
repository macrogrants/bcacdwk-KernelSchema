# E60014　稀疏 MMA 的元数据与 packed stride

SM100 多种稀疏 SS mma_unpack 的 sparse_args 需要一个 uint32_t，编码 TMEM metadata 地址及最低位 id2；先取最低位，再清除此位得到对齐地址。A/B 描述 shared、C/D 在 TMEM。SM120 的 warp 稀疏接口从 A 解出 tA/tE，按 RegTypeA/RegTypeE 检查寄存器数组。

适用条件为 CuTe C++，具体 SM 形态，地址单位、压缩轴和寄存器分别计算。

<a id="contract"></a>

## 输入和验证

检查 size 前先按 atom 的寄存器类型 recast。四个逻辑 FP16 项打包成两个 uint32_t 接口字，大小比较应使用后者。bitmap、压缩稀疏 payload、metadata 的表示与空间各异，不能直接互传。

<a id="sparse-metadata"></a>

## SM100 的稀疏 metadata 和 SM120 的 E fragment 是同一接口吗

在 SM100 的 TF32、F16/BF16、整数、F8F6F4 的具名 SS 稀疏 mma_unpack 路径中，.with(...) 要使 sparse_args 成为恰含一个 uint32_t 的 tuple；D/C 为 TMEM，A/B 在 rmem 中持有 shared descriptor。该值是指向 TMEM metadata 的编码：取最低位作为 id2，再清除该位得到对齐的 metadata 地址。不能把一个普通二维稀疏 mask 指针或两项参数直接塞进 tuple。SM120 的 warp 稀疏接口在 A 端先 unzip 出 tA、tE，再分别重解释为 RegTypeA、RegTypeE 的寄存器数组。对照源必须区分这两种 metadata 所在位置与传递形式。

<a id="recast"></a>

## 大小检查应该数逻辑元素还是 recast 后的寄存器字

MMA unpack 先用 atom 的 ARegisters/BRegisters/CRegisters（适用时还有 D/E）取得元素类型和数组 extent，再 recast 原分片。size(rA)==RegNumA 检的是此时的寄存器项数；若 FP16 两元素打包为一个 uint32_t，四个逻辑半精度元素只有两个接口字。反例是直接把逻辑元素数当 RegNumA，既有可能拒绝合法包，也有可能让错误的布局掩盖在相等的总元素数里。[固定 N 时按累加精度换算寄存器字数](E60005-hopper-gmma-operands.md#accumulator)

<a id="packed-stride"></a>

## packed stride 为什么要求动态字段为整型

固定帮助函数在 (M,K,L) 上有两种密排方式：当第二个轴固定为 1，动态的第 0 轴填 K；若第 0 轴固定为 1，动态的第 1 轴填 M。批维 L>1 时第三步长设为 M×K，L≤1 时设为 0。取 M=3、K=5、L=2，得到 (5,1,15) 或 (1,3,15)；把 L 改成 1，最后一项都变成 0。这些特化以 std::is_integral_v<IntT> 要求可写的动态 stride 类型是整型。固定的 cute::Int<1> 表达单位步长，不能随意用它替需要赋值的 IntT。源中 M、K 来自 int 形状，超大矩阵应检查乘积在实际计算类型内可表示；最后再转 int64 并不能修复先前的溢出。

<a id="complex-warp"></a>

## SM80 的“至少两个 warp”是否只见于实数 FP64 的那个例子

还有另一族明确给同样下限：SM80 complex multistage core 的相应特化先以 CTA 的 M/N/K 分别除 warp tile 求 WarpCount，再检查 M、N 的整除与 WarpCount::kCount>1。该版本的头文件含 complex<double> 和其他具名 complex 实例。这里核的是该选中 core 的 warp 数，不是所有 SM80 kernel 的设备下限。做一一对应的源码抽核时，需核该特化的 A/B 类型和布局。实数 FP64 的 (64,32,16) 对 (32,32,16) 编译对照有单独物证。

<a id="format-code"></a>

## 为 scale 选 descriptor 枚举时，为什么遇到 sizeof(T)==0

SM100 descriptor 中 ScaleFormat 将 UE4M3 和 UE8M0 编成两个不同字段值（顺序为 0、1），调用端的 scale 元素类型必须匹配。to_MXF4Format 的具名分支只把 float_e2m1_t 映到 E2M1。对于未识别的 T，若选到 sizeof(T)==0 的 dependent fallback，实例化会失败。这里不是要求申请一个零字节硬件对象，错误说明应该改选输入表示或真正支持该类型的分支。不同 kind 的格式字段分别核。

<a id="sm120-dense-sparse"></a>

## SM120 的同一输入类型换成稀疏形式，哪一侧的寄存器数变了

SM120 的 16×8×32 稠密与 16×8×64 稀疏 TN atom 使用完整 A/B 有序类型对选择模板。以 E2M1×E2M1→FP32 为例，A 仍为四个 u32，B 从两个增至四个 u32，另需一个 u32 的有序稀疏元数据 E；C 和 D 各四个 float。这个接口暴露的 per-lane 参数与 kernel 的总寄存器占用分开。表只收固定源码中确有对应内联汇编的实例。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60014-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## 稀疏 MMA 如何解释元数据和 scale

同名 A 与 E 分属稀疏值和索引元数据。按完整 sparse atom 查 ValTypeA、ValTypeE、FrgTypeE 与 scale 类型，1/2 CTA 的操作数分片各有自己的定义。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60014-type-selections.tsv)

## 相关条目

[warp MMA 的输入和累加寄存器](E60004-warp-mma-register-fragments.md) · [mma、wgmma、tcgen05 的寄存器与描述符](../ptx/E80005-matrix-mma-fragments-and-descriptors.md)
