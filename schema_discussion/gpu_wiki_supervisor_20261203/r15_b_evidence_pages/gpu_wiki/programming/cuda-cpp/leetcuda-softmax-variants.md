# softmax · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-6d6f9"></a> `softmax_f32_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L161)

<a id="row-8-65230"></a> `softmax_f32x4_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L175)

<a id="row-9-887a7"></a> `safe_softmax_f32_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L201)

<a id="row-10-49eac"></a> `safe_softmax_f32x4_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L215)

<a id="row-11-424be"></a> `safe_softmax_f16_f32_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L250)

<a id="row-12-c989c"></a> `safe_softmax_f16x2_f32_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L264)

<a id="row-13-e1ae1"></a> `safe_softmax_f16x8_pack_f32_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L292)

<a id="row-14-0b6ed"></a> `online_safe_softmax_f32_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L330)

<a id="row-15-ae2a4"></a> `online_safe_softmax_f32x4_pack_per_token_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/softmax.cu#L369)

### S=4096, H=256

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-33-62023"></a> `(见原行)` | 6.34432 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L33) |
| <a id="row-34-62023"></a> `(见原行)` | 4.03881 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L34) |
| <a id="row-35-62023"></a> `(见原行)` | 9.377 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L35) |
| <a id="row-36-62023"></a> `(见原行)` | 7.52211 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L36) |
| <a id="row-37-62023"></a> `(见原行)` | 4.13895 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L37) |
| <a id="row-38-62023"></a> `(见原行)` | 4.22478 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L38) |
| <a id="row-39-62023"></a> `(见原行)` | 6.57797 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L39) |
| <a id="row-41-62023"></a> `(见原行)` | 9.08375 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L41) |
| <a id="row-42-62023"></a> `(见原行)` | 5.26905 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L42) |
| <a id="row-43-62023"></a> `(见原行)` | 4.1914 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L43) |
| <a id="row-44-62023"></a> `(见原行)` | 6.5279 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L44) |

### S=4096, H=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-49-62023"></a> `(见原行)` | 11.3821 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L49) |
| <a id="row-50-62023"></a> `(见原行)` | 5.17607 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L50) |
| <a id="row-51-62023"></a> `(见原行)` | 18.2915 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L51) |
| <a id="row-52-62023"></a> `(见原行)` | 13.5827 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L52) |
| <a id="row-53-62023"></a> `(见原行)` | 5.45502 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L53) |
| <a id="row-54-62023"></a> `(见原行)` | 5.77927 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L54) |
| <a id="row-55-62023"></a> `(见原行)` | 6.64234 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L55) |
| <a id="row-57-62023"></a> `(见原行)` | 17.7526 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L57) |
| <a id="row-58-62023"></a> `(见原行)` | 9.19342 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L58) |
| <a id="row-59-62023"></a> `(见原行)` | 4.21047 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L59) |
| <a id="row-60-62023"></a> `(见原行)` | 6.55174 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L60) |

### S=4096, H=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-65-62023"></a> `(见原行)` | 31.8861 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L65) |
| <a id="row-66-62023"></a> `(见原行)` | 8.6236 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L66) |
| <a id="row-67-62023"></a> `(见原行)` | 48.604 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L67) |
| <a id="row-68-62023"></a> `(见原行)` | 36.8285 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L68) |
| <a id="row-69-62023"></a> `(见原行)` | 9.26733 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L69) |
| <a id="row-70-62023"></a> `(见原行)` | 10.2305 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L70) |
| <a id="row-71-62023"></a> `(见原行)` | 11.7922 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L71) |
| <a id="row-73-62023"></a> `(见原行)` | 47.4453 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L73) |
| <a id="row-74-62023"></a> `(见原行)` | 18.0221 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L74) |
| <a id="row-75-62023"></a> `(见原行)` | 6.07967 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L75) |
| <a id="row-76-62023"></a> `(见原行)` | 10.5023 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L76) |

### S=4096, H=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-81-62023"></a> `(见原行)` | 15.974 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L81) |
| <a id="row-82-62023"></a> `(见原行)` | 20.7233 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L82) |
| <a id="row-83-62023"></a> `(见原行)` | 17.8456 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L83) |
| <a id="row-84-62023"></a> `(见原行)` | 66.9599 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L84) |
| <a id="row-86-62023"></a> `(见原行)` | 48.1558 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L86) |
| <a id="row-87-62023"></a> `(见原行)` | 10.7813 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L87) |
| <a id="row-88-62023"></a> `(见原行)` | 71.1274 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L88) |

### S=4096, H=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-93-62023"></a> `(见原行)` | 186.048 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L93) |
| <a id="row-94-62023"></a> `(见原行)` | 186.496 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L94) |
| <a id="row-95-62023"></a> `(见原行)` | 185.699 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L95) |
| <a id="row-96-62023"></a> `(见原行)` | 187.18 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L96) |
| <a id="row-98-62023"></a> `(见原行)` | 22.3088 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L98) |
| <a id="row-99-62023"></a> `(见原行)` | 82.0899 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L99) |

### S=4096, H=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-104-62023"></a> `(见原行)` | 189.891 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L104) |
| <a id="row-105-62023"></a> `(见原行)` | 190.928 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L105) |

### S=8192, H=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-109-62023"></a> `(见原行)` | 402.77 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L109) |
| <a id="row-110-62023"></a> `(见原行)` | 407.002 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/softmax/README.md#L110) |

[返回softmax 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
