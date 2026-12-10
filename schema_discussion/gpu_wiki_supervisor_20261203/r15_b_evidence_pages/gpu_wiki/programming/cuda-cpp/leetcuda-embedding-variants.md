# embedding · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-8cde6"></a> `embedding_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.cu#L16)

<a id="row-8-565a3"></a> `embedding_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.cu#L25)

<a id="row-9-14dc5"></a> `embedding_f32x4_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.cu#L36)

<a id="row-10-e4241"></a> `embedding_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.cu#L47)

<a id="row-11-32d03"></a> `embedding_f16x8_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.cu#L56)

<a id="row-12-c9b72"></a> `embedding_f16x8_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/embedding.cu#L71)

### MaxV=1024, SeqLen=2048, EmbSize=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-29-e402b"></a> `out_f32` | 5.317 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L29) |
| <a id="row-30-cbb43"></a> `out_f32x4` | 4.125 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L30) |
| <a id="row-31-9d05f"></a> `out_f32x4_pack` | 4.017 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L31) |
| <a id="row-34-d4dc4"></a> `out_f16` | 5.09 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L34) |
| <a id="row-35-ea7b5"></a> `out_f16x8` | 4.089 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L35) |
| <a id="row-36-484c2"></a> `out_f16x8_pack` | 4.041 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L36) |

### MaxV=1024, SeqLen=2048, EmbSize=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-41-e402b"></a> `out_f32` | 11.468 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L41) |
| <a id="row-42-cbb43"></a> `out_f32x4` | 5.364 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L42) |
| <a id="row-43-9d05f"></a> `out_f32x4_pack` | 5.448 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L43) |
| <a id="row-46-d4dc4"></a> `out_f16` | 11.039 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L46) |
| <a id="row-47-ea7b5"></a> `out_f16x8` | 4.971 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L47) |
| <a id="row-48-484c2"></a> `out_f16x8_pack` | 4.065 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L48) |

### MaxV=1024, SeqLen=4096, EmbSize=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-53-e402b"></a> `out_f32` | 8.464 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L53) |
| <a id="row-54-cbb43"></a> `out_f32x4` | 5.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L54) |
| <a id="row-55-9d05f"></a> `out_f32x4_pack` | 5.484 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L55) |
| <a id="row-58-d4dc4"></a> `out_f16` | 8.07 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L58) |
| <a id="row-59-ea7b5"></a> `out_f16x8` | 5.186 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L59) |
| <a id="row-60-484c2"></a> `out_f16x8_pack` | 4.339 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L60) |

### MaxV=1024, SeqLen=4096, EmbSize=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-65-e402b"></a> `out_f32` | 21.017 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L65) |
| <a id="row-66-cbb43"></a> `out_f32x4` | 8.297 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L66) |
| <a id="row-67-9d05f"></a> `out_f32x4_pack` | 8.714 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L67) |
| <a id="row-70-d4dc4"></a> `out_f16` | 20.158 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L70) |
| <a id="row-71-ea7b5"></a> `out_f16x8` | 7.451 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L71) |
| <a id="row-72-484c2"></a> `out_f16x8_pack` | 5.496 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L72) |

### MaxV=4096, SeqLen=2048, EmbSize=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-77-e402b"></a> `out_f32` | 5.329 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L77) |
| <a id="row-78-cbb43"></a> `out_f32x4` | 4.041 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L78) |
| <a id="row-79-9d05f"></a> `out_f32x4_pack` | 4.005 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L79) |
| <a id="row-82-d4dc4"></a> `out_f16` | 5.066 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L82) |
| <a id="row-83-ea7b5"></a> `out_f16x8` | 4.041 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L83) |
| <a id="row-84-484c2"></a> `out_f16x8_pack` | 3.982 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L84) |

### MaxV=4096, SeqLen=2048, EmbSize=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-89-e402b"></a> `out_f32` | 11.575 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L89) |
| <a id="row-90-cbb43"></a> `out_f32x4` | 5.329 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L90) |
| <a id="row-91-9d05f"></a> `out_f32x4_pack` | 5.519 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L91) |
| <a id="row-94-d4dc4"></a> `out_f16` | 11.182 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L94) |
| <a id="row-95-ea7b5"></a> `out_f16x8` | 4.947 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L95) |
| <a id="row-96-484c2"></a> `out_f16x8_pack` | 4.029 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L96) |

### MaxV=4096, SeqLen=4096, EmbSize=512

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-101-e402b"></a> `out_f32` | 8.452 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L101) |
| <a id="row-102-cbb43"></a> `out_f32x4` | 5.424 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L102) |
| <a id="row-103-9d05f"></a> `out_f32x4_pack` | 5.46 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L103) |
| <a id="row-106-d4dc4"></a> `out_f16` | 8.094 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L106) |
| <a id="row-107-ea7b5"></a> `out_f16x8` | 5.186 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L107) |
| <a id="row-108-484c2"></a> `out_f16x8_pack` | 4.339 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L108) |

### MaxV=4096, SeqLen=4096, EmbSize=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-113-e402b"></a> `out_f32` | 21.005 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L113) |
| <a id="row-114-cbb43"></a> `out_f32x4` | 8.404 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L114) |
| <a id="row-115-9d05f"></a> `out_f32x4_pack` | 8.738 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L115) |
| <a id="row-118-d4dc4"></a> `out_f16` | 20.254 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L118) |
| <a id="row-119-ea7b5"></a> `out_f16x8` | 7.451 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L119) |
| <a id="row-120-484c2"></a> `out_f16x8_pack` | 5.472 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/embedding/README.md#L120) |

[返回embedding 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
