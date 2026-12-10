# elu · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-ad261"></a> `elu_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L48)

<a id="row-8-4a837"></a> `elu_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L54)

<a id="row-9-cee24"></a> `elu_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L68)

<a id="row-10-f0bd6"></a> `elu_f16x2_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L74)

<a id="row-11-d4a28"></a> `elu_f16x8_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L85)

<a id="row-12-24e64"></a> `elu_f16x8_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/elu.cu#L114)

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-29-e402b"></a> `out_f32` | 4.29201 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L29) |
| <a id="row-30-cbb43"></a> `out_f32x4` | 3.71671 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L30) |
| <a id="row-33-d4dc4"></a> `out_f16` | 4.45604 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L33) |
| <a id="row-34-e00e7"></a> `out_f16x2` | 2.98023 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L34) |
| <a id="row-35-ea7b5"></a> `out_f16x8` | 2.76542 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L35) |
| <a id="row-36-07319"></a> `out_f16x8pack` | 2.6629 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L36) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-41-e402b"></a> `out_f32` | 5.86891 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L41) |
| <a id="row-42-cbb43"></a> `out_f32x4` | 5.65982 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L42) |
| <a id="row-45-d4dc4"></a> `out_f16` | 6.10733 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L45) |
| <a id="row-46-e00e7"></a> `out_f16x2` | 5.25951 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L46) |
| <a id="row-47-ea7b5"></a> `out_f16x8` | 4.24457 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L47) |
| <a id="row-48-07319"></a> `out_f16x8pack` | 3.93462 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L48) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-53-e402b"></a> `out_f32` | 9.99045 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L53) |
| <a id="row-54-cbb43"></a> `out_f32x4` | 9.68099 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L54) |
| <a id="row-57-d4dc4"></a> `out_f16` | 10.3242 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L57) |
| <a id="row-58-e00e7"></a> `out_f16x2` | 9.87983 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L58) |
| <a id="row-59-ea7b5"></a> `out_f16x8` | 6.68359 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L59) |
| <a id="row-60-07319"></a> `out_f16x8pack` | 5.99647 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L60) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-65-e402b"></a> `out_f32` | 6.96707 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L65) |
| <a id="row-66-cbb43"></a> `out_f32x4` | 5.68914 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L66) |
| <a id="row-69-d4dc4"></a> `out_f16` | 7.49683 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L69) |
| <a id="row-70-e00e7"></a> `out_f16x2` | 4.3025 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L70) |
| <a id="row-71-ea7b5"></a> `out_f16x8` | 4.12726 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L71) |
| <a id="row-72-07319"></a> `out_f16x8pack` | 4.05145 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L72) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-77-e402b"></a> `out_f32` | 9.98878 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L77) |
| <a id="row-78-cbb43"></a> `out_f32x4` | 9.61614 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L78) |
| <a id="row-81-d4dc4"></a> `out_f16` | 10.3259 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L81) |
| <a id="row-82-e00e7"></a> `out_f16x2` | 8.9438 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L82) |
| <a id="row-83-ea7b5"></a> `out_f16x8` | 6.41274 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L83) |
| <a id="row-84-07319"></a> `out_f16x8pack` | 5.98955 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L84) |

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-89-e402b"></a> `out_f32` | 18.244 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L89) |
| <a id="row-90-cbb43"></a> `out_f32x4` | 18.5778 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L90) |
| <a id="row-93-d4dc4"></a> `out_f16` | 17.261 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L93) |
| <a id="row-94-e00e7"></a> `out_f16x2` | 16.6402 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L94) |
| <a id="row-95-ea7b5"></a> `out_f16x8` | 10.056 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L95) |
| <a id="row-96-07319"></a> `out_f16x8pack` | 9.17339 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L96) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-101-e402b"></a> `out_f32` | 11.466 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L101) |
| <a id="row-102-cbb43"></a> `out_f32x4` | 8.86965 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L102) |
| <a id="row-105-d4dc4"></a> `out_f16` | 12.4381 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L105) |
| <a id="row-106-e00e7"></a> `out_f16x2` | 6.32644 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L106) |
| <a id="row-107-ea7b5"></a> `out_f16x8` | 5.85818 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L107) |
| <a id="row-108-07319"></a> `out_f16x8pack` | 6.01745 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L108) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-113-e402b"></a> `out_f32` | 18.2383 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L113) |
| <a id="row-114-cbb43"></a> `out_f32x4` | 18.362 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L114) |
| <a id="row-117-d4dc4"></a> `out_f16` | 17.288 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L117) |
| <a id="row-118-e00e7"></a> `out_f16x2` | 14.8761 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L118) |
| <a id="row-119-ea7b5"></a> `out_f16x8` | 9.81522 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L119) |
| <a id="row-120-07319"></a> `out_f16x8pack` | 9.17029 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L120) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-125-e402b"></a> `out_f32` | 145.906 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L125) |
| <a id="row-126-cbb43"></a> `out_f32x4` | 146.124 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L126) |
| <a id="row-129-d4dc4"></a> `out_f16` | 32.8786 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L129) |
| <a id="row-130-e00e7"></a> `out_f16x2` | 31.709 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L130) |
| <a id="row-131-ea7b5"></a> `out_f16x8` | 18.0724 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L131) |
| <a id="row-132-07319"></a> `out_f16x8pack` | 16.9246 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elu/README.md#L132) |

[返回elu 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
