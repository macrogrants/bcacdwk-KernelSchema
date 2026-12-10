# hardswish · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-4045f"></a> `hardswish_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L55)

<a id="row-8-07713"></a> `hardswish_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L61)

<a id="row-9-b4b5d"></a> `hardswish_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L75)

<a id="row-10-fa687"></a> `hardswish_f16x2_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L81)

<a id="row-11-a5a73"></a> `hardswish_f16x8_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L92)

<a id="row-12-6ab2f"></a> `hardswish_f16x8_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/hardswish.cu#L121)

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-29-e402b"></a> `out_f32` | 3.99518 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L29) |
| <a id="row-30-cbb43"></a> `out_f32x4` | 3.48544 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L30) |
| <a id="row-33-d4dc4"></a> `out_f16` | 4.05478 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L33) |
| <a id="row-34-e00e7"></a> `out_f16x2` | 2.65884 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L34) |
| <a id="row-35-ea7b5"></a> `out_f16x8` | 2.52485 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L35) |
| <a id="row-36-07319"></a> `out_f16x8pack` | 2.42925 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L36) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-41-e402b"></a> `out_f32` | 5.53298 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L41) |
| <a id="row-42-cbb43"></a> `out_f32x4` | 5.28932 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L42) |
| <a id="row-45-d4dc4"></a> `out_f16` | 5.49722 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L45) |
| <a id="row-46-e00e7"></a> `out_f16x2` | 4.71425 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L46) |
| <a id="row-47-ea7b5"></a> `out_f16x8` | 3.79252 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L47) |
| <a id="row-48-07319"></a> `out_f16x8pack` | 3.58367 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L48) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-53-e402b"></a> `out_f32` | 9.3255 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L53) |
| <a id="row-54-cbb43"></a> `out_f32x4` | 8.86083 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L54) |
| <a id="row-57-d4dc4"></a> `out_f16` | 9.24945 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L57) |
| <a id="row-58-e00e7"></a> `out_f16x2` | 9.08136 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L58) |
| <a id="row-59-ea7b5"></a> `out_f16x8` | 6.14285 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L59) |
| <a id="row-60-07319"></a> `out_f16x8pack` | 5.55348 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L60) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-65-e402b"></a> `out_f32` | 6.54101 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L65) |
| <a id="row-66-cbb43"></a> `out_f32x4` | 5.31363 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L66) |
| <a id="row-69-d4dc4"></a> `out_f16` | 6.76942 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L69) |
| <a id="row-70-e00e7"></a> `out_f16x2` | 3.8352 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L70) |
| <a id="row-71-ea7b5"></a> `out_f16x8` | 3.84569 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L71) |
| <a id="row-72-07319"></a> `out_f16x8pack` | 3.7291 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L72) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-77-e402b"></a> `out_f32` | 9.32741 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L77) |
| <a id="row-78-cbb43"></a> `out_f32x4` | 9.64785 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L78) |
| <a id="row-81-d4dc4"></a> `out_f16` | 9.25016 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L81) |
| <a id="row-82-e00e7"></a> `out_f16x2` | 7.96676 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L82) |
| <a id="row-83-ea7b5"></a> `out_f16x8` | 5.87964 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L83) |
| <a id="row-84-07319"></a> `out_f16x8pack` | 5.51319 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L84) |

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-89-e402b"></a> `out_f32` | 17.066 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L89) |
| <a id="row-90-cbb43"></a> `out_f32x4` | 17.2279 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L90) |
| <a id="row-93-d4dc4"></a> `out_f16` | 16.8903 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L93) |
| <a id="row-94-e00e7"></a> `out_f16x2` | 16.6531 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L94) |
| <a id="row-95-ea7b5"></a> `out_f16x8` | 10.0091 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L95) |
| <a id="row-96-07319"></a> `out_f16x8pack` | 9.16457 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L96) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-101-e402b"></a> `out_f32` | 11.7545 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L101) |
| <a id="row-102-cbb43"></a> `out_f32x4` | 8.92878 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L102) |
| <a id="row-105-d4dc4"></a> `out_f16` | 12.2192 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L105) |
| <a id="row-106-e00e7"></a> `out_f16x2` | 6.19817 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L106) |
| <a id="row-107-ea7b5"></a> `out_f16x8` | 5.86224 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L107) |
| <a id="row-108-07319"></a> `out_f16x8pack` | 5.51724 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L108) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-113-e402b"></a> `out_f32` | 18.506 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L113) |
| <a id="row-114-cbb43"></a> `out_f32x4` | 18.2702 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L114) |
| <a id="row-117-d4dc4"></a> `out_f16` | 16.8946 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L117) |
| <a id="row-118-e00e7"></a> `out_f16x2` | 14.4687 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L118) |
| <a id="row-119-ea7b5"></a> `out_f16x8` | 9.79257 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L119) |
| <a id="row-120-07319"></a> `out_f16x8pack` | 9.15074 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L120) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-125-e402b"></a> `out_f32` | 145.313 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L125) |
| <a id="row-126-cbb43"></a> `out_f32x4` | 145.741 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L126) |
| <a id="row-129-d4dc4"></a> `out_f16` | 32.0594 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L129) |
| <a id="row-130-e00e7"></a> `out_f16x2` | 31.709 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L130) |
| <a id="row-131-ea7b5"></a> `out_f16x8` | 18.2488 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L131) |
| <a id="row-132-07319"></a> `out_f16x8pack` | 16.7706 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hardswish/README.md#L132) |

[返回hardswish 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
