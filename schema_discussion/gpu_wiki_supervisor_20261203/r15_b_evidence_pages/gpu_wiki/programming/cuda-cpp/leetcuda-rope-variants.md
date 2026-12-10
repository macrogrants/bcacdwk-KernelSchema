# rope · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-9-5417e"></a> `rope_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/rope.cu#L20)

### M=4096, N=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-28-e402b"></a> `out_f32` | 6.247 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L28) |
| <a id="row-29-9d05f"></a> `out_f32x4_pack` | 5.484 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L29) |

### M=4096, N=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-34-e402b"></a> `out_f32` | 10.335 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L34) |
| <a id="row-35-9d05f"></a> `out_f32x4_pack` | 8.714 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L35) |

### M=8192, N=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-40-e402b"></a> `out_f32` | 10.288 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L40) |
| <a id="row-41-9d05f"></a> `out_f32x4_pack` | 8.75 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L41) |

### M=8192, N=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-46-e402b"></a> `out_f32` | 18.394 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L46) |
| <a id="row-47-9d05f"></a> `out_f32x4_pack` | 15.33 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rope/README.md#L47) |

[返回rope 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
