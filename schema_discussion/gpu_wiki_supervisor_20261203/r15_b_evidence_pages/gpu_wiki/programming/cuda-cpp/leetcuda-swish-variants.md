# swish · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-47423"></a> `swish_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L24)

<a id="row-8-6ddb5"></a> `swish_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L30)

<a id="row-9-8fd0a"></a> `swish_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L49)

<a id="row-10-25954"></a> `swish_f16x2_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L55)

<a id="row-11-a5e07"></a> `swish_f16x8_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L66)

<a id="row-12-82520"></a> `swish_f16x8_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/swish.cu#L95)

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-29-e402b"></a> `out_f32` | 12.465 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L29) |
| <a id="row-30-cbb43"></a> `out_f32x4` | 10.0651 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L30) |
| <a id="row-33-d4dc4"></a> `out_f16` | 12.9933 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L33) |
| <a id="row-34-e00e7"></a> `out_f16x2` | 10.3612 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L34) |
| <a id="row-35-ea7b5"></a> `out_f16x8` | 9.7959 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L35) |
| <a id="row-36-07319"></a> `out_f16x8pack` | 9.72557 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L36) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-41-e402b"></a> `out_f32` | 14.1599 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L41) |
| <a id="row-42-cbb43"></a> `out_f32x4` | 11.5972 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L42) |
| <a id="row-45-d4dc4"></a> `out_f16` | 14.7388 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L45) |
| <a id="row-46-e00e7"></a> `out_f16x2` | 14.0488 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L46) |
| <a id="row-47-ea7b5"></a> `out_f16x8` | 11.2715 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L47) |
| <a id="row-48-07319"></a> `out_f16x8pack` | 11.0152 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L48) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-53-e402b"></a> `out_f32` | 19.5928 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L53) |
| <a id="row-54-cbb43"></a> `out_f32x4` | 16.0587 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L54) |
| <a id="row-57-d4dc4"></a> `out_f16` | 20.7827 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L57) |
| <a id="row-58-e00e7"></a> `out_f16x2` | 17.2916 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L58) |
| <a id="row-59-ea7b5"></a> `out_f16x8` | 14.8942 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L59) |
| <a id="row-60-07319"></a> `out_f16x8pack` | 13.5164 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L60) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-65-e402b"></a> `out_f32` | 16.402 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L65) |
| <a id="row-66-cbb43"></a> `out_f32x4` | 11.8003 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L66) |
| <a id="row-69-d4dc4"></a> `out_f16` | 17.5803 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L69) |
| <a id="row-70-e00e7"></a> `out_f16x2` | 12.3615 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L70) |
| <a id="row-71-ea7b5"></a> `out_f16x8` | 11.0934 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L71) |
| <a id="row-72-07319"></a> `out_f16x8pack` | 10.9179 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L72) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-77-e402b"></a> `out_f32` | 19.5768 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L77) |
| <a id="row-78-cbb43"></a> `out_f32x4` | 14.9679 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L78) |
| <a id="row-81-d4dc4"></a> `out_f16` | 20.8592 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L81) |
| <a id="row-82-e00e7"></a> `out_f16x2` | 19.6152 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L82) |
| <a id="row-83-ea7b5"></a> `out_f16x8` | 13.8624 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L83) |
| <a id="row-84-07319"></a> `out_f16x8pack` | 13.3493 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L84) |

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-89-e402b"></a> `out_f32` | 30.3607 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L89) |
| <a id="row-90-cbb43"></a> `out_f32x4` | 23.3922 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L90) |
| <a id="row-93-d4dc4"></a> `out_f16` | 32.9199 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L93) |
| <a id="row-94-e00e7"></a> `out_f16x2` | 25.9047 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L94) |
| <a id="row-95-ea7b5"></a> `out_f16x8` | 20.2799 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L95) |
| <a id="row-96-07319"></a> `out_f16x8pack` | 18.1181 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L96) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-101-e402b"></a> `out_f32` | 24.2708 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L101) |
| <a id="row-102-cbb43"></a> `out_f32x4` | 15.1522 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L102) |
| <a id="row-105-d4dc4"></a> `out_f16` | 26.793 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L105) |
| <a id="row-106-e00e7"></a> `out_f16x2` | 16.1731 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L106) |
| <a id="row-107-ea7b5"></a> `out_f16x8` | 13.5777 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L107) |
| <a id="row-108-07319"></a> `out_f16x8pack` | 13.2425 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L108) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-113-e402b"></a> `out_f32` | 30.3073 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L113) |
| <a id="row-114-cbb43"></a> `out_f32x4` | 21.5008 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L114) |
| <a id="row-117-d4dc4"></a> `out_f16` | 32.8951 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L117) |
| <a id="row-118-e00e7"></a> `out_f16x2` | 30.7312 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L118) |
| <a id="row-119-ea7b5"></a> `out_f16x8` | 18.6286 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L119) |
| <a id="row-120-07319"></a> `out_f16x8pack` | 17.7286 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L120) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-125-e402b"></a> `out_f32` | 192.548 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L125) |
| <a id="row-126-cbb43"></a> `out_f32x4` | 192.588 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L126) |
| <a id="row-129-d4dc4"></a> `out_f16` | 56.8922 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L129) |
| <a id="row-130-e00e7"></a> `out_f16x2` | 43.3593 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L130) |
| <a id="row-131-ea7b5"></a> `out_f16x8` | 30.9665 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L131) |
| <a id="row-132-07319"></a> `out_f16x8pack` | 27.0665 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swish/README.md#L132) |

[返回swish 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
