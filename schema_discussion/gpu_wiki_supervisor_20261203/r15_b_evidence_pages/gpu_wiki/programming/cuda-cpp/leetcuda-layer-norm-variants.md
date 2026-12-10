# layer-norm · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-0e029"></a> `layer_norm_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L55)

<a id="row-8-ef140"></a> `layer_norm_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L85)

<a id="row-9-0614b"></a> `layer_norm_f16_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L179)

<a id="row-10-5a8fc"></a> `layer_norm_f16x2_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L210)

<a id="row-11-f1586"></a> `layer_norm_f16x8_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L262)

<a id="row-12-affb7"></a> `layer_norm_f16x8_pack_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L356)

<a id="row-13-c8f52"></a> `layer_norm_f16x8_pack_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L410)

<a id="row-14-770e2"></a> `layer_norm_f16_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/layer_norm.cu#L328)

### N=4096, K=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-31-e402b"></a> `out_f32` | 18.986 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L31) |
| <a id="row-32-cbb43"></a> `out_f32x4` | 6.00958 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L32) |
| <a id="row-35-3dc08"></a> `out_f16f16` | 18.6665 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L35) |
| <a id="row-36-b95d3"></a> `out_f16f32` | 18.9707 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L36) |
| <a id="row-37-40562"></a> `out_f16x2f16` | 9.52697 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L37) |
| <a id="row-38-606a3"></a> `out_f16x8f16` | 4.70805 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L38) |
| <a id="row-39-2acef"></a> `out_f16x8packf16` | 4.27437 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L39) |
| <a id="row-40-7e16a"></a> `out_f16x8packf32` | 4.18639 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L40) |

### N=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-46-e402b"></a> `out_f32` | 51.2276 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L46) |
| <a id="row-47-cbb43"></a> `out_f32x4` | 10.711 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L47) |
| <a id="row-50-3dc08"></a> `out_f16f16` | 53.1793 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L50) |
| <a id="row-51-b95d3"></a> `out_f16f32` | 50.621 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L51) |
| <a id="row-52-40562"></a> `out_f16x2f16` | 18.5544 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L52) |
| <a id="row-53-606a3"></a> `out_f16x8f16` | 7.42888 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L53) |
| <a id="row-54-2acef"></a> `out_f16x8packf16` | 6.45399 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L54) |
| <a id="row-55-7e16a"></a> `out_f16x8packf32` | 6.34456 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L55) |

### N=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-61-cbb43"></a> `out_f32x4` | 22.0065 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L61) |
| <a id="row-64-40562"></a> `out_f16x2f16` | 53.5235 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L64) |
| <a id="row-65-606a3"></a> `out_f16x8f16` | 13.7768 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L65) |
| <a id="row-66-2acef"></a> `out_f16x8packf16` | 11.5464 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L66) |
| <a id="row-67-7e16a"></a> `out_f16x8packf32` | 11.6658 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L67) |

### N=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-73-cbb43"></a> `out_f32x4` | 188.846 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L73) |
| <a id="row-76-606a3"></a> `out_f16x8f16` | 33.2539 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L76) |
| <a id="row-77-2acef"></a> `out_f16x8packf16` | 24.0138 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L77) |
| <a id="row-78-7e16a"></a> `out_f16x8packf32` | 23.8173 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L78) |

### N=4096, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-84-606a3"></a> `out_f16x8f16` | 193.068 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L84) |
| <a id="row-85-2acef"></a> `out_f16x8packf16` | 186.659 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L85) |
| <a id="row-86-7e16a"></a> `out_f16x8packf32` | 186.577 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L86) |

### N=8192, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-92-606a3"></a> `out_f16x8f16` | 383.666 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L92) |
| <a id="row-93-2acef"></a> `out_f16x8packf16` | 407.896 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L93) |
| <a id="row-94-7e16a"></a> `out_f16x8packf32` | 408.181 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/layer-norm/README.md#L94) |

[返回layer-norm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
