# CUTLASS half_t · 何时使用原生转换，边界怎样验

CUDA device 编译且 __CUDA_ARCH__ 至少为 530 时，CUTLASS 的 half_t 数值转换走硬件 intrinsic。host 编译没有这个设备宏。改动调用参数的类型会改变选中的 intrinsic 或回退路径；仅看到源码中反复出现 530 无法判断实际调用的是哪一个。

<a id="conversion-path"></a>

### 选择转换方向和输入类型

| 调用方向 | SM 5.3 及以上的设备路径 | 其他编译路径 |
|---|---|---|
| float → half_t | __float2half_rn，舍入至最近偶数 | host 启用 F16C 时可用最近舍入指令，否则由软件按符号、指数与尾数转换。 |
| 带符号 int → half_t | __int2half_rn | 先转为 float 再走浮点转换。 |
| unsigned → half_t | __uint2half_rn | 先转为 float 再走浮点转换。 |
| half_t → float | __half2float，扩展已有半精度表示 | host 可用 F16C，其他路径从半精度位型构造 FP32。 |

同一版本其他依赖半精度比较/算术的算子也可能检查 530；这些是另外的操作。上述四行只回答 convert 的方向与舍入。[浮点缩窄与舍入](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L195-L269) · [整数与扩展路径](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/half.h#L274-L345)

<a id="ties"></a>

### 如何检测错误的截断、次正规或有符号零

在 1 附近，FP16 相邻两个数之差为 2⁻¹⁰。输入 1+2⁻¹¹ 恰在中点，输出应回到最低保留位为偶数的 1；将尾数往上移一个刻度，中点会向上取到第二个邻数。以下是按固定头在 host C++17 下执行得到的原始 16 位编码。

| FP32 输入 | 应得 FP16 位型 | 检验目的 |
|---|---|---|
| 1 + 2⁻¹¹ | 0x3c00 | 偶端在下 |
| 1 + 3·2⁻¹¹ | 0x3c02 | 偶端在上 |
| 2⁻²⁴ / 2⁻²⁵ | 0x0001 / 0x0000 | 最小次正规与到零的中点 |
| 65504 / 65520 | 0x7bff / 0x7c00 | 最大有限值与溢出边界 |
| −0.0 | 0x8000 | 零的符号 |

可在包含 CUTLASS 头的主机程序中复验：

~~~cpp
#include <cassert>
#include <cmath>
#include "cutlass/half.h"
int main() {
  float midpoint = 1.0f + std::ldexp(1.0f, -11);
  assert(cutlass::half_t(midpoint).raw() == 0x3c00);
  assert(cutlass::half_t(2049).raw() == 0x6800);
  assert(cutlass::half_t(2051u).raw() == 0x6802);
}
~~~

要检查自己 kernel 的设备路径，分别保留编译参数、PTX/cubin 和实际输出。host 边界测试能验证这里的位型预期，不能替代目标卡计时。

[返回CUTLASS half_t 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
