# E50021　half、BF16 与窄格式的转换边界

FP16 的最近偶数规则可用两个中点区分。1+2⁻¹¹ 舍为 0x3c00，1+3·2⁻¹¹ 舍为 0x3c02；2⁻²⁴ 与 2⁻²⁵ 分别是 0x0001 与 0x0000。65504、65520 分别得最大有限 0x7bff 与 +Inf 0x7c00，−0 保留 0x8000。芯片的 FTZ、饱和转换或其他 dtype 会改变边界。

适用条件为 CUDA C++，CUTLASS、CUDA 各自类型和 target；存储格式与计算分开。

<a id="contract"></a>

## 输入和验证

在支持的设备路径 CUTLASS half_t 由 __float2half_rn 等进行转换；host 可走 F16C 或软件实现。BF16 的指数/尾数字段不同，二者同为 16 位并不共享位型。检查输入、累加和最终窄化各自模式。

<a id="conversion-path"></a>

## 选择转换方向和输入类型

| 调用方向 | SM 5.3 及以上的设备路径 | 其他编译路径 |
| --- | --- | --- |
| float → half_t | __float2half_rn，舍入至最近偶数 | host 启用 F16C 时可用最近舍入指令，否则由软件按符号、指数与尾数转换 |
| 带符号 int → half_t | __int2half_rn | 先转为 float 再走浮点转换 |
| unsigned → half_t | __uint2half_rn | 先转为 float 再走浮点转换 |
| half_t → float | __half2float，扩展已有半精度表示 | host 可用 F16C，其他路径从半精度位型构造 FP32 |

<a id="ties"></a>

## 如何检测错误的截断、次正规或有符号零

在 1 附近，FP16 相邻两个数之差为 2⁻¹⁰。输入 1+2⁻¹¹ 恰在中点，输出应回到最低保留位为偶数的 1；将尾数往上移一个刻度，中点会向上取到第二个邻数。以下是按该版本的头文件在 host C++17 下执行得到的原始 16 位编码。

<a id="detail-4"></a>

| FP32 输入 | 应得 FP16 位型 | 检验目的 |
| --- | --- | --- |
| 1 + 2⁻¹¹ | 0x3c00 | 偶端在下 |
| 1 + 3·2⁻¹¹ | 0x3c02 | 偶端在上 |
| 2⁻²⁴ / 2⁻²⁵ | 0x0001 / 0x0000 | 最小次正规与到零的中点 |
| 65504 / 65520 | 0x7bff / 0x7c00 | 最大有限值与溢出边界 |
| −0.0 | 0x8000 | 零的符号 |

<a id="native-float2half"></a>

## __float2half

<a id="native-float2half-rn"></a>
<a id="native-half2float"></a>

从函数名核对源与目标格式：`_rn` 为最近偶数舍入，`_rz` 为向零截断；`__half2float` 只扩展已有 FP16，无法恢复窄化时丢弃的尾数位。例如在 1 附近的中点 1+2⁻¹¹，`__float2half_rn` 选 1，随后再扩回 FP32 仍为 1。

<a id="detail-6"></a>

从 FP8 转为 FP16 时，先用 `Base::convert_fp8_to_float(x.storage)` 由 FP8 位型解出 `float`，再经 `__float2half` 窄化为 FP16；幅值截断与特殊值行为由这两步转换依次决定。

## 相关条目

[PTX 数值、位操作与 warp 集合指令](../ptx/E80006-vector-conversion-and-warp-votes.md) · [比较器、原位输出和浮点容差](E50022-numeric-oracles-and-observable-outputs.md)
