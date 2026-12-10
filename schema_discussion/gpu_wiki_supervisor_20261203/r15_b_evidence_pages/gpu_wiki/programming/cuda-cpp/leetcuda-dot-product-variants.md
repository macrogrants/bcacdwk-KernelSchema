# dot-product · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-540a6"></a> `dot_prod_f32_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L35)

<a id="row-8-2547b"></a> `dot_prod_f32x4_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L63)

<a id="row-9-1b23f"></a> `dot_prod_f16_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L113)

<a id="row-10-74b2e"></a> `dot_prod_f16x2_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L138)

<a id="row-11-fddce"></a> `dot_prod_f16x8_pack_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/dot_product.cu#L167)

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-27-387bc"></a> `out_f32f32` | 11.2484 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L27) |
| <a id="row-28-4533c"></a> `out_f32x4f32` | 11.3413 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L28) |
| <a id="row-31-b95d3"></a> `out_f16f32` | 11.102 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L31) |
| <a id="row-32-f9878"></a> `out_f16x2f32` | 11.2266 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L32) |
| <a id="row-33-7e16a"></a> `out_f16x8packf32` | 10.9982 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L33) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-38-387bc"></a> `out_f32f32` | 16.31 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L38) |
| <a id="row-39-4533c"></a> `out_f32x4f32` | 11.1673 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L39) |
| <a id="row-42-b95d3"></a> `out_f16f32` | 15.5439 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L42) |
| <a id="row-43-f9878"></a> `out_f16x2f32` | 10.9997 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L43) |
| <a id="row-44-7e16a"></a> `out_f16x8packf32` | 11.1289 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L44) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-49-387bc"></a> `out_f32f32` | 27.9157 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L49) |
| <a id="row-50-4533c"></a> `out_f32x4f32` | 12.3611 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L50) |
| <a id="row-53-b95d3"></a> `out_f16f32` | 27.7758 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L53) |
| <a id="row-54-f9878"></a> `out_f16x2f32` | 15.5661 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L54) |
| <a id="row-55-7e16a"></a> `out_f16x8packf32` | 11.1425 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L55) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-60-387bc"></a> `out_f32f32` | 15.5103 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L60) |
| <a id="row-61-4533c"></a> `out_f32x4f32` | 11.153 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L61) |
| <a id="row-64-b95d3"></a> `out_f16f32` | 15.4598 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L64) |
| <a id="row-65-f9878"></a> `out_f16x2f32` | 11.009 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L65) |
| <a id="row-66-7e16a"></a> `out_f16x8packf32` | 11.1175 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L66) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-71-387bc"></a> `out_f32f32` | 27.6694 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L71) |
| <a id="row-72-4533c"></a> `out_f32x4f32` | 12.2385 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L72) |
| <a id="row-75-b95d3"></a> `out_f16f32` | 27.6442 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L75) |
| <a id="row-76-f9878"></a> `out_f16x2f32` | 15.4796 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L76) |
| <a id="row-77-7e16a"></a> `out_f16x8packf32` | 11.1363 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L77) |

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-82-387bc"></a> `out_f32f32` | 52.316 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L82) |
| <a id="row-83-4533c"></a> `out_f32x4f32` | 20.4351 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L83) |
| <a id="row-86-b95d3"></a> `out_f16f32` | 52.1882 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L86) |
| <a id="row-87-f9878"></a> `out_f16x2f32` | 27.7541 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L87) |
| <a id="row-88-7e16a"></a> `out_f16x8packf32` | 12.2876 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L88) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-93-387bc"></a> `out_f32f32` | 27.6751 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L93) |
| <a id="row-94-4533c"></a> `out_f32x4f32` | 12.0316 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L94) |
| <a id="row-97-b95d3"></a> `out_f16f32` | 27.6661 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L97) |
| <a id="row-98-f9878"></a> `out_f16x2f32` | 15.4767 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L98) |
| <a id="row-99-7e16a"></a> `out_f16x8packf32` | 11.1227 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L99) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-104-387bc"></a> `out_f32f32` | 52.3186 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L104) |
| <a id="row-105-4533c"></a> `out_f32x4f32` | 20.4432 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L105) |
| <a id="row-108-b95d3"></a> `out_f16f32` | 52.1426 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L108) |
| <a id="row-109-f9878"></a> `out_f16x2f32` | 27.6666 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L109) |
| <a id="row-110-7e16a"></a> `out_f16x8packf32` | 12.2831 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L110) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-115-387bc"></a> `out_f32f32` | 173.626 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L115) |
| <a id="row-116-4533c"></a> `out_f32x4f32` | 180.441 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L116) |
| <a id="row-119-b95d3"></a> `out_f16f32` | 101.001 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L119) |
| <a id="row-120-f9878"></a> `out_f16x2f32` | 52.1414 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L120) |
| <a id="row-121-7e16a"></a> `out_f16x8packf32` | 20.4301 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/dot-product/README.md#L121) |

[返回dot-product 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
