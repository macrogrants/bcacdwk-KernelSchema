# rms-norm · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-6b709"></a> `rms_norm_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L55)

<a id="row-8-cbe7b"></a> `rms_norm_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L78)

<a id="row-9-401f6"></a> `rms_norm_f16_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L161)

<a id="row-10-dc709"></a> `rms_norm_f16x2_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L183)

<a id="row-11-ec61c"></a> `rms_norm_f16x8_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L224)

<a id="row-12-d679c"></a> `rms_norm_f16x8_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L268)

<a id="row-13-16552"></a> `rms_norm_f16x8_pack_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L340)

<a id="row-14-ab2d5"></a> `rms_norm_f16x8_pack_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L379)

<a id="row-15-8d043"></a> `rms_norm_f16_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/rms_norm.cu#L319)

### N=4096, K=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-31-e402b"></a> `out_f32` | 11.9817 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L31) |
| <a id="row-32-cbb43"></a> `out_f32x4` | 5.17488 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L32) |
| <a id="row-35-3dc08"></a> `out_f16f16` | 12.0099 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L35) |
| <a id="row-36-b95d3"></a> `out_f16f32` | 11.8041 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L36) |
| <a id="row-37-40562"></a> `out_f16x2f16` | 6.70171 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L37) |
| <a id="row-38-606a3"></a> `out_f16x8f16` | 4.1182 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L38) |
| <a id="row-39-f9c34"></a> `out_f16x8f32` | 4.11677 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L39) |
| <a id="row-40-2acef"></a> `out_f16x8packf16` | 4.1163 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L40) |
| <a id="row-41-7e16a"></a> `out_f16x8packf32` | 3.99137 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L41) |

### N=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-46-e402b"></a> `out_f32` | 33.9866 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L46) |
| <a id="row-47-cbb43"></a> `out_f32x4` | 8.62885 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L47) |
| <a id="row-50-3dc08"></a> `out_f16f16` | 35.2623 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L50) |
| <a id="row-51-b95d3"></a> `out_f16f32` | 33.0229 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L51) |
| <a id="row-52-40562"></a> `out_f16x2f16` | 12.1565 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L52) |
| <a id="row-53-606a3"></a> `out_f16x8f16` | 6.32071 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L53) |
| <a id="row-54-f9c34"></a> `out_f16x8f32` | 6.3169 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L54) |
| <a id="row-55-2acef"></a> `out_f16x8packf16` | 5.2824 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L55) |
| <a id="row-56-7e16a"></a> `out_f16x8packf32` | 5.19514 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L56) |

### N=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-61-cbb43"></a> `out_f32x4` | 16.5069 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L61) |
| <a id="row-64-40562"></a> `out_f16x2f16` | 34.9712 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L64) |
| <a id="row-65-606a3"></a> `out_f16x8f16` | 12.5418 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L65) |
| <a id="row-66-f9c34"></a> `out_f16x8f32` | 12.5358 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L66) |
| <a id="row-67-2acef"></a> `out_f16x8packf16` | 9.03535 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L67) |
| <a id="row-68-7e16a"></a> `out_f16x8packf32` | 8.9438 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L68) |

### N=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-73-cbb43"></a> `out_f32x4` | 187.837 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L73) |
| <a id="row-76-606a3"></a> `out_f16x8f16` | 36.0579 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L76) |
| <a id="row-77-f9c34"></a> `out_f16x8f32` | 36.0553 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L77) |
| <a id="row-78-2acef"></a> `out_f16x8packf16` | 17.1847 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L78) |
| <a id="row-79-7e16a"></a> `out_f16x8packf32` | 17.3557 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L79) |

### N=4096, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-84-606a3"></a> `out_f16x8f16` | 192.93 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L84) |
| <a id="row-85-f9c34"></a> `out_f16x8f32` | 192.989 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L85) |
| <a id="row-86-2acef"></a> `out_f16x8packf16` | 184.976 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L86) |
| <a id="row-87-7e16a"></a> `out_f16x8packf32` | 184.797 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L87) |

### N=8192, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-92-606a3"></a> `out_f16x8f16` | 381.698 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L92) |
| <a id="row-93-f9c34"></a> `out_f16x8f32` | 382.642 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L93) |
| <a id="row-94-2acef"></a> `out_f16x8packf16` | 407.948 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L94) |
| <a id="row-95-7e16a"></a> `out_f16x8packf32` | 407.474 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/rms-norm/README.md#L95) |

[返回rms-norm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
