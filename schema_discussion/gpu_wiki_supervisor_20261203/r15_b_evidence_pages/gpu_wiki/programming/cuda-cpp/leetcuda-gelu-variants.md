# gelu · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-4e9c6"></a> `gelu_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L64)

<a id="row-8-3adef"></a> `gelu_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L74)

<a id="row-9-c872c"></a> `gelu_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L97)

<a id="row-10-a866d"></a> `gelu_f16x2_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L107)

<a id="row-11-3343f"></a> `gelu_f16x8_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L123)

<a id="row-12-e328d"></a> `gelu_f16x8_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/gelu.cu#L166)

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-29-e402b"></a> `out_f32` | 134.257 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L29) |
| <a id="row-30-cbb43"></a> `out_f32x4` | 141.288 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L30) |
| <a id="row-33-d4dc4"></a> `out_f16` | 121.203 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L33) |
| <a id="row-34-e00e7"></a> `out_f16x2` | 121.224 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L34) |
| <a id="row-35-ea7b5"></a> `out_f16x8` | 41.9698 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L35) |
| <a id="row-36-07319"></a> `out_f16x8pack` | 42.1529 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L36) |
| <a id="row-117-e402b"></a> `out_f32` | 83.6368 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L117) |
| <a id="row-118-cbb43"></a> `out_f32x4` | 95.0551 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L118) |
| <a id="row-121-d4dc4"></a> `out_f16` | 28.1396 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L121) |
| <a id="row-122-e00e7"></a> `out_f16x2` | 19.0651 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L122) |
| <a id="row-123-ea7b5"></a> `out_f16x8` | 16.6428 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L123) |
| <a id="row-124-07319"></a> `out_f16x8pack` | 14.7483 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L124) |

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-57-e402b"></a> `out_f32` | 16.2189 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L57) |
| <a id="row-58-cbb43"></a> `out_f32x4` | 12.784 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L58) |
| <a id="row-61-d4dc4"></a> `out_f16` | 6.63781 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L61) |
| <a id="row-62-e00e7"></a> `out_f16x2` | 3.66306 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L62) |
| <a id="row-63-ea7b5"></a> `out_f16x8` | 3.43323 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L63) |
| <a id="row-64-07319"></a> `out_f16x8pack` | 3.31473 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L64) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-69-e402b"></a> `out_f32` | 22.2368 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L69) |
| <a id="row-70-cbb43"></a> `out_f32x4` | 23.6781 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L70) |
| <a id="row-73-d4dc4"></a> `out_f16` | 8.3437 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L73) |
| <a id="row-74-e00e7"></a> `out_f16x2` | 7.84707 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L74) |
| <a id="row-75-ea7b5"></a> `out_f16x8` | 4.99964 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L75) |
| <a id="row-76-07319"></a> `out_f16x8pack` | 4.61078 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L76) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-81-e402b"></a> `out_f32` | 42.7363 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L81) |
| <a id="row-82-cbb43"></a> `out_f32x4` | 50.1194 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L82) |
| <a id="row-85-d4dc4"></a> `out_f16` | 14.9512 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L85) |
| <a id="row-86-e00e7"></a> `out_f16x2` | 10.3974 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L86) |
| <a id="row-87-ea7b5"></a> `out_f16x8` | 9.36055 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L87) |
| <a id="row-88-07319"></a> `out_f16x8pack` | 8.45838 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L88) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-93-e402b"></a> `out_f32` | 30.0989 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L93) |
| <a id="row-94-cbb43"></a> `out_f32x4` | 22.8968 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L94) |
| <a id="row-97-d4dc4"></a> `out_f16` | 11.7381 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L97) |
| <a id="row-98-e00e7"></a> `out_f16x2` | 5.65076 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L98) |
| <a id="row-99-ea7b5"></a> `out_f16x8` | 5.0261 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L99) |
| <a id="row-100-07319"></a> `out_f16x8pack` | 4.57048 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L100) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-105-e402b"></a> `out_f32` | 42.7353 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L105) |
| <a id="row-106-cbb43"></a> `out_f32x4` | 43.8616 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L106) |
| <a id="row-109-d4dc4"></a> `out_f16` | 14.9586 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L109) |
| <a id="row-110-e00e7"></a> `out_f16x2` | 14.0734 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L110) |
| <a id="row-111-ea7b5"></a> `out_f16x8` | 7.96247 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L111) |
| <a id="row-112-07319"></a> `out_f16x8pack` | 7.34925 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L112) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-129-e402b"></a> `out_f32` | 57.9057 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L129) |
| <a id="row-130-cbb43"></a> `out_f32x4` | 43.1724 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L130) |
| <a id="row-133-d4dc4"></a> `out_f16` | 21.9831 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L133) |
| <a id="row-134-e00e7"></a> `out_f16x2` | 9.64355 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L134) |
| <a id="row-135-ea7b5"></a> `out_f16x8` | 7.80869 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L135) |
| <a id="row-136-07319"></a> `out_f16x8pack` | 7.29132 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L136) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-141-e402b"></a> `out_f32` | 83.6384 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L141) |
| <a id="row-142-cbb43"></a> `out_f32x4` | 84.3189 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L142) |
| <a id="row-145-d4dc4"></a> `out_f16` | 28.1351 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L145) |
| <a id="row-146-e00e7"></a> `out_f16x2` | 26.4306 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L146) |
| <a id="row-147-ea7b5"></a> `out_f16x8` | 13.8331 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L147) |
| <a id="row-148-07319"></a> `out_f16x8pack` | 12.7392 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L148) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-153-e402b"></a> `out_f32` | 191.136 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L153) |
| <a id="row-154-cbb43"></a> `out_f32x4` | 203.716 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L154) |
| <a id="row-157-d4dc4"></a> `out_f16` | 54.5132 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L157) |
| <a id="row-158-e00e7"></a> `out_f16x2` | 36.3378 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L158) |
| <a id="row-159-ea7b5"></a> `out_f16x8` | 31.1546 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L159) |
| <a id="row-160-07319"></a> `out_f16x8pack` | 27.3588 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L160) |

[返回gelu 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
