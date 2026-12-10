# hardshrink · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-efded"></a> `hardshrink_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L54)

<a id="row-8-12379"></a> `hardshrink_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L60)

<a id="row-9-0dc37"></a> `hardshrink_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L74)

<a id="row-10-87157"></a> `hardshrink_f16x2_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L80)

<a id="row-11-77b9e"></a> `hardshrink_f16x8_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L91)

<a id="row-12-b2771"></a> `hardshrink_f16x8_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/hardshrink.cu#L120)

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-29-e402b"></a> `out_f32` | 4.28367 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L29) |
| <a id="row-30-cbb43"></a> `out_f32x4` | 3.70097 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L30) |
| <a id="row-33-d4dc4"></a> `out_f16` | 4.17209 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L33) |
| <a id="row-34-e00e7"></a> `out_f16x2` | 2.8069 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L34) |
| <a id="row-35-ea7b5"></a> `out_f16x8` | 2.66337 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L35) |
| <a id="row-36-07319"></a> `out_f16x8pack` | 2.55847 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L36) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-41-e402b"></a> `out_f32` | 5.88202 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L41) |
| <a id="row-42-cbb43"></a> `out_f32x4` | 5.65958 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L42) |
| <a id="row-45-d4dc4"></a> `out_f16` | 5.89466 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L45) |
| <a id="row-46-e00e7"></a> `out_f16x2` | 4.84967 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L46) |
| <a id="row-47-ea7b5"></a> `out_f16x8` | 4.04549 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L47) |
| <a id="row-48-07319"></a> `out_f16x8pack` | 3.91698 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L48) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-53-e402b"></a> `out_f32` | 10.0112 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L53) |
| <a id="row-54-cbb43"></a> `out_f32x4` | 9.53746 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L54) |
| <a id="row-57-d4dc4"></a> `out_f16` | 10.0575 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L57) |
| <a id="row-58-e00e7"></a> `out_f16x2` | 9.77778 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L58) |
| <a id="row-59-ea7b5"></a> `out_f16x8` | 6.5136 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L59) |
| <a id="row-60-07319"></a> `out_f16x8pack` | 5.92923 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L60) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-65-e402b"></a> `out_f32` | 6.93989 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L65) |
| <a id="row-66-cbb43"></a> `out_f32x4` | 5.67746 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L66) |
| <a id="row-69-d4dc4"></a> `out_f16` | 6.94394 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L69) |
| <a id="row-70-e00e7"></a> `out_f16x2` | 4.00567 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L70) |
| <a id="row-71-ea7b5"></a> `out_f16x8` | 3.97611 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L71) |
| <a id="row-72-07319"></a> `out_f16x8pack` | 3.91245 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L72) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-77-e402b"></a> `out_f32` | 10.0155 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L77) |
| <a id="row-78-cbb43"></a> `out_f32x4` | 9.60755 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L78) |
| <a id="row-81-d4dc4"></a> `out_f16` | 10.0586 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L81) |
| <a id="row-82-e00e7"></a> `out_f16x2` | 8.10075 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L82) |
| <a id="row-83-ea7b5"></a> `out_f16x8` | 6.22988 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L83) |
| <a id="row-84-07319"></a> `out_f16x8pack` | 5.91063 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L84) |

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-89-e402b"></a> `out_f32` | 18.2805 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L89) |
| <a id="row-90-cbb43"></a> `out_f32x4` | 18.6171 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L90) |
| <a id="row-93-d4dc4"></a> `out_f16` | 16.7694 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L93) |
| <a id="row-94-e00e7"></a> `out_f16x2` | 16.5901 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L94) |
| <a id="row-95-ea7b5"></a> `out_f16x8` | 9.97281 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L95) |
| <a id="row-96-07319"></a> `out_f16x8pack` | 9.01723 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L96) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-101-e402b"></a> `out_f32` | 11.2374 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L101) |
| <a id="row-102-cbb43"></a> `out_f32x4` | 8.85844 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L102) |
| <a id="row-105-d4dc4"></a> `out_f16` | 11.4417 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L105) |
| <a id="row-106-e00e7"></a> `out_f16x2` | 5.80645 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L106) |
| <a id="row-107-ea7b5"></a> `out_f16x8` | 5.70226 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L107) |
| <a id="row-108-07319"></a> `out_f16x8pack` | 5.86438 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L108) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-113-e402b"></a> `out_f32` | 18.2774 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L113) |
| <a id="row-114-cbb43"></a> `out_f32x4` | 18.1806 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L114) |
| <a id="row-117-d4dc4"></a> `out_f16` | 16.7666 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L117) |
| <a id="row-118-e00e7"></a> `out_f16x2` | 13.3696 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L118) |
| <a id="row-119-ea7b5"></a> `out_f16x8` | 9.68409 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L119) |
| <a id="row-120-07319"></a> `out_f16x8pack` | 9.05466 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L120) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-125-e402b"></a> `out_f32` | 145.303 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L125) |
| <a id="row-126-cbb43"></a> `out_f32x4` | 145.723 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L126) |
| <a id="row-129-d4dc4"></a> `out_f16` | 31.9257 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L129) |
| <a id="row-130-e00e7"></a> `out_f16x2` | 31.7316 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L130) |
| <a id="row-131-ea7b5"></a> `out_f16x8` | 18.9779 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L131) |
| <a id="row-132-07319"></a> `out_f16x8pack` | 17.0221 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardshrink/README.md#L132) |

[返回hardshrink 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
