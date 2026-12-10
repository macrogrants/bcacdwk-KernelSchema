# elementwise · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-12b1d"></a> `elementwise_add_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L23)

<a id="row-8-1bb1e"></a> `elementwise_add_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L33)

<a id="row-9-c9cfd"></a> `elementwise_add_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L55)

<a id="row-10-d5d11"></a> `elementwise_add_f16x2_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L62)

<a id="row-11-e136a"></a> `elementwise_add_f16x8_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L76)

<a id="row-12-6f5da"></a> `elementwise_add_f16x8_pack_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/elementwise.cu#L107)

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-29-e402b"></a> `out_f32` | 5.98025 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L29) |
| <a id="row-30-cbb43"></a> `out_f32x4` | 4.10318 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L30) |
| <a id="row-33-d4dc4"></a> `out_f16` | 5.48601 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L33) |
| <a id="row-34-e00e7"></a> `out_f16x2` | 3.89791 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L34) |
| <a id="row-35-ea7b5"></a> `out_f16x8` | 3.8693 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L35) |
| <a id="row-36-07319"></a> `out_f16x8pack` | 3.8631 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L36) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-41-e402b"></a> `out_f32` | 7.42459 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L41) |
| <a id="row-42-cbb43"></a> `out_f32x4` | 6.18076 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L42) |
| <a id="row-45-d4dc4"></a> `out_f16` | 6.91319 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L45) |
| <a id="row-46-e00e7"></a> `out_f16x2` | 6.12307 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L46) |
| <a id="row-47-ea7b5"></a> `out_f16x8` | 5.7292 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L47) |
| <a id="row-48-07319"></a> `out_f16x8pack` | 3.93581 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L48) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-53-e402b"></a> `out_f32` | 13.2227 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L53) |
| <a id="row-54-cbb43"></a> `out_f32x4` | 12.3234 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L54) |
| <a id="row-57-d4dc4"></a> `out_f16` | 12.0328 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L57) |
| <a id="row-58-e00e7"></a> `out_f16x2` | 10.3114 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L58) |
| <a id="row-59-ea7b5"></a> `out_f16x8` | 11.4365 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L59) |
| <a id="row-60-07319"></a> `out_f16x8pack` | 6.15382 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L60) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-65-e402b"></a> `out_f32` | 10.3197 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L65) |
| <a id="row-66-cbb43"></a> `out_f32x4` | 6.23751 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L66) |
| <a id="row-69-d4dc4"></a> `out_f16` | 9.49526 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L69) |
| <a id="row-70-e00e7"></a> `out_f16x2` | 4.59051 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L70) |
| <a id="row-71-ea7b5"></a> `out_f16x8` | 5.63455 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L71) |
| <a id="row-72-07319"></a> `out_f16x8pack` | 4.08101 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L72) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-77-e402b"></a> `out_f32` | 13.1915 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L77) |
| <a id="row-78-cbb43"></a> `out_f32x4` | 10.572 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L78) |
| <a id="row-81-d4dc4"></a> `out_f16` | 12.0287 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L81) |
| <a id="row-82-e00e7"></a> `out_f16x2` | 10.4735 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L82) |
| <a id="row-83-ea7b5"></a> `out_f16x8` | 9.78184 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L83) |
| <a id="row-84-07319"></a> `out_f16x8pack` | 6.08325 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L84) |

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-89-e402b"></a> `out_f32` | 51.6827 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L89) |
| <a id="row-90-cbb43"></a> `out_f32x4` | 51.5683 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L90) |
| <a id="row-93-d4dc4"></a> `out_f16` | 22.2795 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L93) |
| <a id="row-94-e00e7"></a> `out_f16x2` | 18.9028 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L94) |
| <a id="row-95-ea7b5"></a> `out_f16x8` | 21.1647 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L95) |
| <a id="row-96-07319"></a> `out_f16x8pack` | 10.6599 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L96) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-101-e402b"></a> `out_f32` | 18.8944 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L101) |
| <a id="row-102-cbb43"></a> `out_f32x4` | 10.6983 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L102) |
| <a id="row-105-d4dc4"></a> `out_f16` | 17.2532 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L105) |
| <a id="row-106-e00e7"></a> `out_f16x2` | 7.4923 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L106) |
| <a id="row-107-ea7b5"></a> `out_f16x8` | 9.516 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L107) |
| <a id="row-108-07319"></a> `out_f16x8pack` | 6.11234 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L108) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-113-e402b"></a> `out_f32` | 31.6143 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L113) |
| <a id="row-114-cbb43"></a> `out_f32x4` | 24.308 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L114) |
| <a id="row-117-d4dc4"></a> `out_f16` | 22.2757 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L117) |
| <a id="row-118-e00e7"></a> `out_f16x2` | 19.2618 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L118) |
| <a id="row-119-ea7b5"></a> `out_f16x8` | 17.7333 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L119) |
| <a id="row-120-07319"></a> `out_f16x8pack` | 10.6835 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L120) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-125-e402b"></a> `out_f32` | 283.034 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L125) |
| <a id="row-126-cbb43"></a> `out_f32x4` | 288.026 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L126) |
| <a id="row-129-d4dc4"></a> `out_f16` | 74.0807 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L129) |
| <a id="row-130-e00e7"></a> `out_f16x2` | 53.6215 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L130) |
| <a id="row-131-ea7b5"></a> `out_f16x8` | 54.0688 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L131) |
| <a id="row-132-07319"></a> `out_f16x8pack` | 51.3389 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/elementwise/README.md#L132) |

[返回elementwise 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
