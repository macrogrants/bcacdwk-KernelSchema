# hgemv · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-f26c2"></a> `hgemv_k32_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L34)

<a id="row-8-47178"></a> `hgemv_k128_f16x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L59)

<a id="row-9-0813c"></a> `hgemv_k16_f16_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv.cu#L94)

<a id="row-10-3a141"></a> `hgemv_f16_cute_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L39)

<a id="row-11-11906"></a> `hgemv_f16x8_cute_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L112)

<a id="row-12-d802a"></a> `hgemv_tensor_core_cute_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L194)

### 作者本段未单独标明几何

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-28-4e0e1"></a> `out_k32f16` | 3.24011 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L28) |
| <a id="row-29-fdf90"></a> `out_k128f16x4` | 3.227 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L29) |
| <a id="row-30-afd6e"></a> `out_hgemv_f16_cute` | 3.18646 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L30) |
| <a id="row-31-f51ad"></a> `out_hgemv_f16x8_cute` | 3.23176 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L31) |
| <a id="row-32-d8104"></a> `out_hgemv_tensor_core_cute` | 5.31912 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L32) |
| <a id="row-35-db951"></a> `out_k16f16` | 3.39985 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L35) |
| <a id="row-36-afd6e"></a> `out_hgemv_f16_cute` | 3.23296 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L36) |
| <a id="row-37-f51ad"></a> `out_hgemv_f16x8_cute` | 3.19839 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L37) |
| <a id="row-38-d8104"></a> `out_hgemv_tensor_core_cute` | 3.05891 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/README.md#L38) |

[返回hgemv 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
