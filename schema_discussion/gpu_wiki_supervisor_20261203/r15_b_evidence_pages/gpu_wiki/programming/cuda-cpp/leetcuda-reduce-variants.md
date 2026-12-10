# reduce · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-9-a4227"></a> `block_all_reduce_sum_f32_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L35)

<a id="row-10-dd80b"></a> `block_all_reduce_sum_f32x4_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L62)

<a id="row-11-12d41"></a> `block_all_reduce_sum_f16_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L114)

<a id="row-12-7b195"></a> `block_all_reduce_sum_f16_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L140)

<a id="row-13-31e5e"></a> `block_all_reduce_sum_f16x2_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L195)

<a id="row-14-2947a"></a> `block_all_reduce_sum_f16x2_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L166)

<a id="row-15-2b83a"></a> `block_all_reduce_sum_f16x8_pack_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L224)

<a id="row-16-cfceb"></a> `block_all_reduce_sum_f16x8_pack_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L261)

<a id="row-17-e2465"></a> `block_all_reduce_sum_bf16_bf16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L322)

<a id="row-18-28bb4"></a> `block_all_reduce_sum_bf16_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L351)

<a id="row-19-69aad"></a> `block_all_reduce_sum_bf16x8_pack_bf16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L440)

<a id="row-20-1e085"></a> `block_all_reduce_sum_bf16x8_pack_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L478)

<a id="row-21-8ca01"></a> `block_all_reduce_sum_bf16x2_bf16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L379)

<a id="row-22-18d61"></a> `block_all_reduce_sum_bf16x2_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L410)

<a id="row-23-c0d3b"></a> `block_all_reduce_sum_fp8_e4m3_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L544)

<a id="row-24-55199"></a> `block_all_reduce_sum_fp8_e5m2_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L574)

<a id="row-25-b897c"></a> `block_all_reduce_sum_fp8_e4m3x16_pack_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L605)

<a id="row-26-f828c"></a> `block_all_reduce_sum_fp8_e5m2x16_pack_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L641)

<a id="row-27-e5d2f"></a> `block_all_reduce_sum_i8_i32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L697)

<a id="row-28-00172"></a> `block_all_reduce_sum_i8x16_pack_i32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/block_all_reduce.cu#L722)

### S=1024, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-70-387bc"></a> `out_f32f32` | 11.0486 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L70) |
| <a id="row-71-4533c"></a> `out_f32x4f32` | 10.9377 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L71) |
| <a id="row-74-3dc08"></a> `out_f16f16` | 10.849 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L74) |
| <a id="row-75-b95d3"></a> `out_f16f32` | 10.8275 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L75) |
| <a id="row-76-f9878"></a> `out_f16x2f32` | 11.044 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L76) |
| <a id="row-77-40562"></a> `out_f16x2f16` | 11.0419 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L77) |
| <a id="row-78-2acef"></a> `out_f16x8packf16` | 10.845 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L78) |
| <a id="row-79-7e16a"></a> `out_f16x8packf32` | 10.8175 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L79) |
| <a id="row-82-58dff"></a> `out_bf16bf16` | 10.747 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L82) |
| <a id="row-83-f5985"></a> `out_bf16f32` | 14.3676 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L83) |
| <a id="row-84-dcfa2"></a> `out_bf16x2f32` | 10.9677 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L84) |
| <a id="row-85-0e9b2"></a> `out_bf16x2bf16` | 11.0254 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L85) |
| <a id="row-86-4a28a"></a> `out_bf16x8packf32` | 10.8631 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L86) |
| <a id="row-87-606eb"></a> `out_bf16x8packbf16` | 10.8156 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L87) |
| <a id="row-90-c3fc2"></a> `out_f8e4m3f16` | 10.8593 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L90) |
| <a id="row-91-49009"></a> `out_f8e4m3x16packf16` | 10.8023 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L91) |
| <a id="row-94-56a08"></a> `out_f8e5m2f16` | 10.8385 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L94) |
| <a id="row-95-90a80"></a> `out_f8e5m2x16packf16` | 10.8533 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L95) |
| <a id="row-98-2e420"></a> `out_i8i32` | 11.0042 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L98) |
| <a id="row-99-92dae"></a> `out_i8x16packi32` | 10.8287 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L99) |

### S=1024, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-104-387bc"></a> `out_f32f32` | 15.4054 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L104) |
| <a id="row-105-4533c"></a> `out_f32x4f32` | 10.9208 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L105) |
| <a id="row-108-3dc08"></a> `out_f16f16` | 15.2852 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L108) |
| <a id="row-109-b95d3"></a> `out_f16f32` | 15.2435 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L109) |
| <a id="row-110-f9878"></a> `out_f16x2f32` | 10.8087 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L110) |
| <a id="row-111-40562"></a> `out_f16x2f16` | 10.8457 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L111) |
| <a id="row-112-2acef"></a> `out_f16x8packf16` | 10.9065 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L112) |
| <a id="row-113-7e16a"></a> `out_f16x8packf32` | 10.8838 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L113) |
| <a id="row-116-58dff"></a> `out_bf16bf16` | 15.7177 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L116) |
| <a id="row-117-f5985"></a> `out_bf16f32` | 15.2504 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L117) |
| <a id="row-118-dcfa2"></a> `out_bf16x2f32` | 10.7615 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L118) |
| <a id="row-119-0e9b2"></a> `out_bf16x2bf16` | 10.7443 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L119) |
| <a id="row-120-4a28a"></a> `out_bf16x8packf32` | 10.8888 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L120) |
| <a id="row-121-606eb"></a> `out_bf16x8packbf16` | 10.8731 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L121) |
| <a id="row-124-c3fc2"></a> `out_f8e4m3f16` | 15.5299 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L124) |
| <a id="row-125-49009"></a> `out_f8e4m3x16packf16` | 10.843 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L125) |
| <a id="row-128-56a08"></a> `out_f8e5m2f16` | 15.5323 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L128) |
| <a id="row-129-90a80"></a> `out_f8e5m2x16packf16` | 10.8712 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L129) |
| <a id="row-132-2e420"></a> `out_i8i32` | 15.6145 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L132) |
| <a id="row-133-92dae"></a> `out_i8x16packi32` | 10.8655 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L133) |

### S=1024, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-138-387bc"></a> `out_f32f32` | 27.7579 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L138) |
| <a id="row-139-4533c"></a> `out_f32x4f32` | 11.0347 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L139) |
| <a id="row-142-3dc08"></a> `out_f16f16` | 27.4773 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L142) |
| <a id="row-143-b95d3"></a> `out_f16f32` | 27.432 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L143) |
| <a id="row-144-f9878"></a> `out_f16x2f32` | 11.3413 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L144) |
| <a id="row-145-40562"></a> `out_f16x2f16` | 11.3924 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L145) |
| <a id="row-146-2acef"></a> `out_f16x8packf16` | 10.9658 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L146) |
| <a id="row-147-7e16a"></a> `out_f16x8packf32` | 10.9925 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L147) |
| <a id="row-150-58dff"></a> `out_bf16bf16` | 28.3952 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L150) |
| <a id="row-151-f5985"></a> `out_bf16f32` | 27.4239 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L151) |
| <a id="row-152-dcfa2"></a> `out_bf16x2f32` | 11.306 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L152) |
| <a id="row-153-0e9b2"></a> `out_bf16x2bf16` | 11.5893 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L153) |
| <a id="row-154-4a28a"></a> `out_bf16x8packf32` | 11.0061 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L154) |
| <a id="row-155-606eb"></a> `out_bf16x8packbf16` | 10.9274 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L155) |
| <a id="row-158-c3fc2"></a> `out_f8e4m3f16` | 28.106 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L158) |
| <a id="row-159-49009"></a> `out_f8e4m3x16packf16` | 10.9389 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L159) |
| <a id="row-162-56a08"></a> `out_f8e5m2f16` | 27.9942 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L162) |
| <a id="row-163-90a80"></a> `out_f8e5m2x16packf16` | 10.9584 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L163) |
| <a id="row-166-2e420"></a> `out_i8i32` | 28.0647 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L166) |
| <a id="row-167-92dae"></a> `out_i8x16packi32` | 10.8738 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L167) |

### S=2048, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-172-387bc"></a> `out_f32f32` | 15.372 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L172) |
| <a id="row-173-4533c"></a> `out_f32x4f32` | 10.9587 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L173) |
| <a id="row-176-3dc08"></a> `out_f16f16` | 15.2109 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L176) |
| <a id="row-177-b95d3"></a> `out_f16f32` | 15.2082 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L177) |
| <a id="row-178-f9878"></a> `out_f16x2f32` | 10.9801 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L178) |
| <a id="row-179-40562"></a> `out_f16x2f16` | 10.962 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L179) |
| <a id="row-180-2acef"></a> `out_f16x8packf16` | 10.9982 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L180) |
| <a id="row-181-7e16a"></a> `out_f16x8packf32` | 10.9897 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L181) |
| <a id="row-184-58dff"></a> `out_bf16bf16` | 15.6875 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L184) |
| <a id="row-185-f5985"></a> `out_bf16f32` | 15.2109 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L185) |
| <a id="row-186-dcfa2"></a> `out_bf16x2f32` | 10.9684 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L186) |
| <a id="row-187-0e9b2"></a> `out_bf16x2bf16` | 11.0123 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L187) |
| <a id="row-188-4a28a"></a> `out_bf16x8packf32` | 11.025 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L188) |
| <a id="row-189-606eb"></a> `out_bf16x8packbf16` | 10.9558 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L189) |
| <a id="row-192-c3fc2"></a> `out_f8e4m3f16` | 15.5234 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L192) |
| <a id="row-193-49009"></a> `out_f8e4m3x16packf16` | 10.9739 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L193) |
| <a id="row-196-56a08"></a> `out_f8e5m2f16` | 15.5203 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L196) |
| <a id="row-197-90a80"></a> `out_f8e5m2x16packf16` | 11.0216 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L197) |
| <a id="row-200-2e420"></a> `out_i8i32` | 15.5292 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L200) |
| <a id="row-201-92dae"></a> `out_i8x16packi32` | 10.8547 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L201) |

### S=2048, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-206-387bc"></a> `out_f32f32` | 27.7293 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L206) |
| <a id="row-207-4533c"></a> `out_f32x4f32` | 10.9839 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L207) |
| <a id="row-210-3dc08"></a> `out_f16f16` | 27.4098 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L210) |
| <a id="row-211-b95d3"></a> `out_f16f32` | 27.4079 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L211) |
| <a id="row-212-f9878"></a> `out_f16x2f32` | 15.6825 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L212) |
| <a id="row-213-40562"></a> `out_f16x2f16` | 15.538 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L213) |
| <a id="row-214-2acef"></a> `out_f16x8packf16` | 11.0083 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L214) |
| <a id="row-215-7e16a"></a> `out_f16x8packf32` | 10.9897 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L215) |
| <a id="row-218-58dff"></a> `out_bf16bf16` | 28.3785 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L218) |
| <a id="row-219-f5985"></a> `out_bf16f32` | 27.4062 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L219) |
| <a id="row-220-dcfa2"></a> `out_bf16x2f32` | 15.5694 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L220) |
| <a id="row-221-0e9b2"></a> `out_bf16x2bf16` | 16.2165 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L221) |
| <a id="row-222-4a28a"></a> `out_bf16x8packf32` | 10.9799 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L222) |
| <a id="row-223-606eb"></a> `out_bf16x8packbf16` | 10.9239 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L223) |
| <a id="row-226-c3fc2"></a> `out_f8e4m3f16` | 27.992 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L226) |
| <a id="row-227-49009"></a> `out_f8e4m3x16packf16` | 10.9947 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L227) |
| <a id="row-230-56a08"></a> `out_f8e5m2f16` | 27.9829 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L230) |
| <a id="row-231-90a80"></a> `out_f8e5m2x16packf16` | 11.0004 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L231) |
| <a id="row-234-2e420"></a> `out_i8i32` | 28.0542 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L234) |
| <a id="row-235-92dae"></a> `out_i8x16packi32` | 10.9205 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L235) |

### S=2048, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-240-387bc"></a> `out_f32f32` | 52.5699 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L240) |
| <a id="row-241-4533c"></a> `out_f32x4f32` | 18.4884 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L241) |
| <a id="row-244-3dc08"></a> `out_f16f16` | 51.9721 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L244) |
| <a id="row-245-b95d3"></a> `out_f16f32` | 51.9626 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L245) |
| <a id="row-246-f9878"></a> `out_f16x2f32` | 19.2485 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L246) |
| <a id="row-247-40562"></a> `out_f16x2f16` | 19.4006 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L247) |
| <a id="row-248-2acef"></a> `out_f16x8packf16` | 11.0643 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L248) |
| <a id="row-249-7e16a"></a> `out_f16x8packf32` | 11.0488 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L249) |
| <a id="row-252-58dff"></a> `out_bf16bf16` | 53.7541 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L252) |
| <a id="row-253-f5985"></a> `out_bf16f32` | 51.955 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L253) |
| <a id="row-254-dcfa2"></a> `out_bf16x2f32` | 19.2535 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L254) |
| <a id="row-255-0e9b2"></a> `out_bf16x2bf16` | 19.732 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L255) |
| <a id="row-256-4a28a"></a> `out_bf16x8packf32` | 11.0786 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L256) |
| <a id="row-257-606eb"></a> `out_bf16x8packbf16` | 11.0724 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L257) |
| <a id="row-260-c3fc2"></a> `out_f8e4m3f16` | 53.0963 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L260) |
| <a id="row-261-49009"></a> `out_f8e4m3x16packf16` | 11.0524 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L261) |
| <a id="row-264-56a08"></a> `out_f8e5m2f16` | 53.0963 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L264) |
| <a id="row-265-90a80"></a> `out_f8e5m2x16packf16` | 11.0872 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L265) |
| <a id="row-268-2e420"></a> `out_i8i32` | 53.3876 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L268) |
| <a id="row-269-92dae"></a> `out_i8x16packi32` | 11.2226 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L269) |

### S=4096, K=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-274-387bc"></a> `out_f32f32` | 27.7266 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L274) |
| <a id="row-275-4533c"></a> `out_f32x4f32` | 10.9191 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L275) |
| <a id="row-278-3dc08"></a> `out_f16f16` | 27.4157 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L278) |
| <a id="row-279-b95d3"></a> `out_f16f32` | 27.4084 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L279) |
| <a id="row-280-f9878"></a> `out_f16x2f32` | 11.2574 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L280) |
| <a id="row-281-40562"></a> `out_f16x2f16` | 11.3137 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L281) |
| <a id="row-282-2acef"></a> `out_f16x8packf16` | 10.9384 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L282) |
| <a id="row-283-7e16a"></a> `out_f16x8packf32` | 10.9427 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L283) |
| <a id="row-286-58dff"></a> `out_bf16bf16` | 28.3604 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L286) |
| <a id="row-287-f5985"></a> `out_bf16f32` | 27.4024 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L287) |
| <a id="row-288-dcfa2"></a> `out_bf16x2f32` | 11.2283 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L288) |
| <a id="row-289-0e9b2"></a> `out_bf16x2bf16` | 11.5073 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L289) |
| <a id="row-290-4a28a"></a> `out_bf16x8packf32` | 11.0319 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L290) |
| <a id="row-291-606eb"></a> `out_bf16x8packbf16` | 10.9389 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L291) |
| <a id="row-294-c3fc2"></a> `out_f8e4m3f16` | 27.9839 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L294) |
| <a id="row-295-49009"></a> `out_f8e4m3x16packf16` | 10.8967 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L295) |
| <a id="row-298-56a08"></a> `out_f8e5m2f16` | 27.9982 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L298) |
| <a id="row-299-90a80"></a> `out_f8e5m2x16packf16` | 10.9792 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L299) |
| <a id="row-302-2e420"></a> `out_i8i32` | 28.0523 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L302) |
| <a id="row-303-92dae"></a> `out_i8x16packi32` | 11.0664 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L303) |

### S=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-308-387bc"></a> `out_f32f32` | 52.5601 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L308) |
| <a id="row-309-4533c"></a> `out_f32x4f32` | 12.8393 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L309) |
| <a id="row-312-3dc08"></a> `out_f16f16` | 51.9755 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L312) |
| <a id="row-313-b95d3"></a> `out_f16f32` | 51.9657 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L313) |
| <a id="row-314-f9878"></a> `out_f16x2f32` | 28.2621 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L314) |
| <a id="row-315-40562"></a> `out_f16x2f16` | 28.0521 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L315) |
| <a id="row-316-2acef"></a> `out_f16x8packf16` | 10.9448 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L316) |
| <a id="row-317-7e16a"></a> `out_f16x8packf32` | 10.8745 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L317) |
| <a id="row-320-58dff"></a> `out_bf16bf16` | 53.7567 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L320) |
| <a id="row-321-f5985"></a> `out_bf16f32` | 51.9512 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L321) |
| <a id="row-322-dcfa2"></a> `out_bf16x2f32` | 28.0743 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L322) |
| <a id="row-323-0e9b2"></a> `out_bf16x2bf16` | 29.3412 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L323) |
| <a id="row-324-4a28a"></a> `out_bf16x8packf32` | 10.957 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L324) |
| <a id="row-325-606eb"></a> `out_bf16x8packbf16` | 10.8929 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L325) |
| <a id="row-328-c3fc2"></a> `out_f8e4m3f16` | 53.1013 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L328) |
| <a id="row-329-49009"></a> `out_f8e4m3x16packf16` | 11.0643 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L329) |
| <a id="row-332-56a08"></a> `out_f8e5m2f16` | 53.1013 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L332) |
| <a id="row-333-90a80"></a> `out_f8e5m2x16packf16` | 11.0979 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L333) |
| <a id="row-336-2e420"></a> `out_i8i32` | 53.3717 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L336) |
| <a id="row-337-92dae"></a> `out_i8x16packi32` | 11.2209 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L337) |

### S=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-342-387bc"></a> `out_f32f32` | 102.271 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L342) |
| <a id="row-343-4533c"></a> `out_f32x4f32` | 33.6132 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L343) |
| <a id="row-346-3dc08"></a> `out_f16f16` | 100.973 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L346) |
| <a id="row-347-b95d3"></a> `out_f16f32` | 100.953 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L347) |
| <a id="row-348-f9878"></a> `out_f16x2f32` | 35.3348 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L348) |
| <a id="row-349-40562"></a> `out_f16x2f16` | 35.7258 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L349) |
| <a id="row-350-2acef"></a> `out_f16x8packf16` | 13.1126 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L350) |
| <a id="row-351-7e16a"></a> `out_f16x8packf32` | 13.0897 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L351) |
| <a id="row-354-58dff"></a> `out_bf16bf16` | 104.502 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L354) |
| <a id="row-355-f5985"></a> `out_bf16f32` | 100.954 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L355) |
| <a id="row-356-dcfa2"></a> `out_bf16x2f32` | 35.336 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L356) |
| <a id="row-357-0e9b2"></a> `out_bf16x2bf16` | 36.2027 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L357) |
| <a id="row-358-4a28a"></a> `out_bf16x8packf32` | 13.104 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L358) |
| <a id="row-359-606eb"></a> `out_bf16x8packbf16` | 13.6809 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L359) |
| <a id="row-362-c3fc2"></a> `out_f8e4m3f16` | 103.218 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L362) |
| <a id="row-363-49009"></a> `out_f8e4m3x16packf16` | 11.2326 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L363) |
| <a id="row-366-56a08"></a> `out_f8e5m2f16` | 103.254 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L366) |
| <a id="row-367-90a80"></a> `out_f8e5m2x16packf16` | 11.1935 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L367) |
| <a id="row-370-2e420"></a> `out_i8i32` | 103.707 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L370) |
| <a id="row-371-92dae"></a> `out_i8x16packi32` | 11.3311 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/reduce/README.md#L371) |

[返回reduce 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
