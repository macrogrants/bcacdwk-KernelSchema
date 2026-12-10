# 稀疏 MMA 与矩阵布局 · metadata、寄存器数和 packed stride 的适用域

先确定被选中的类型/架构与存储空间；相似的 is_integral、sizeof 或 size 谓词可以服务于不同问题。下面每个判断均从执行它的特化追到实际使用者。

<a id="sparse-metadata"></a>

### SM100 的稀疏 metadata 和 SM120 的 E fragment 是同一接口吗

在 SM100 的 TF32、F16/BF16、整数、F8F6F4 的具名 SS 稀疏 mma_unpack 路径中，.with(...) 要使 sparse_args 成为恰含一个 uint32_t 的 tuple；D/C 为 TMEM，A/B 在 rmem 中持有 shared descriptor。该值是指向 TMEM metadata 的编码：取最低位作为 id2，再清除该位得到对齐的 metadata 地址。不能把一个普通二维稀疏 mask 指针或两项参数直接塞进 tuple。SM120 的 warp 稀疏接口在 A 端先 unzip 出 tA、tE，再分别重解释为 RegTypeA、RegTypeE 的寄存器数组。对照源必须区分这两种 metadata 所在位置与传递形式。[SM100 的空间、单项 tuple 和最低位](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1756-L1795) · [SM120 的 A/E 拆包和按寄存器检查](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120_sparse.hpp#L148-L181)

<a id="recast"></a>

### 大小检查应该数逻辑元素还是 recast 后的寄存器字

MMA unpack 先用 atom 的 ARegisters/BRegisters/CRegisters（适用时还有 D/E）取得元素类型和数组 extent，再 recast 原分片。size(rA)==RegNumA 检的是此时的寄存器项数；若 FP16 两元素打包为一个 uint32_t，四个逻辑半精度元素只有两个接口字。反例是直接把逻辑元素数当 RegNumA，既有可能拒绝合法包，也有可能让错误的布局掩盖在相等的总元素数里。[recast 和各 operand 的数组 extent](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120_sparse.hpp#L148-L180) · [同一 N 因累加精度不同而改变字数](hopper-mma-operands.md#accumulator)

<a id="packed-stride"></a>

### packed stride 为什么要求动态字段为整型

固定帮助函数在 (M,K,L) 上有两种密排方式：当第二个轴固定为 1，动态的第 0 轴填 K；若第 0 轴固定为 1，动态的第 1 轴填 M。批维 L>1 时第三步长设为 M×K，L≤1 时设为 0。取 M=3、K=5、L=2，得到 (5,1,15) 或 (1,3,15)；把 L 改成 1，最后一项都变成 0。这些特化以 std::is_integral_v<IntT> 要求可写的动态 stride 类型是整型。固定的 cute::Int<1> 表达单位步长，不能随意用它替需要赋值的 IntT。源中 M、K 来自 int 形状，超大矩阵应检查乘积在实际计算类型内可表示；最后再转 int64 并不能修复先前的溢出。[两类 major 和 batch=1/多 batch 的赋值](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/packed_stride.hpp#L45-L109) · [MoE 内部两种对应路径](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/moe_stride_utils.hpp#L40-L75)

<a id="complex-warp"></a>

### SM80 的“至少两个 warp”是否只见于实数 FP64 的那个例子

还有另一族明确给同样下限：SM80 complex multistage core 的相应特化先以 CTA 的 M/N/K 分别除 warp tile 求 WarpCount，再检查 M、N 的整除与 WarpCount::kCount>1。固定头含 complex<double> 和其他具名 complex 实例。这里核的是该选中 core 的 warp 数，不是所有 SM80 kernel 的设备下限。做一一对应的源码抽核时，需核该特化的 A/B 类型和布局。实数 FP64 的 (64,32,16) 对 (32,32,16) 编译对照有单独物证。[complex<double> 单个特化的计算、整除和下限](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L94-L141) · [独立实数 FP64 编译对照](../cuda-cpp/target-selection.md#sm80-fp64-warp-count)

<a id="format-code"></a>

### 为 scale 选 descriptor 枚举时，为什么遇到 sizeof(T)==0

SM100 descriptor 中 ScaleFormat 将 UE4M3 和 UE8M0 编成两个不同字段值（顺序为 0、1），调用端的 scale 元素类型必须匹配。to_MXF4Format 的具名分支只把 float_e2m1_t 映到 E2M1。对于未识别的 T，若选到 sizeof(T)==0 的 dependent fallback，实例化会失败。这里不是要求申请一个零字节硬件对象，错误说明应该改选输入表示或真正支持该类型的分支。不同 kind 的格式字段分别核。[MXF4 与 scale 枚举的两个独立选择](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_desc.hpp#L207-L238)

[返回稀疏 MMA 与矩阵布局 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)
