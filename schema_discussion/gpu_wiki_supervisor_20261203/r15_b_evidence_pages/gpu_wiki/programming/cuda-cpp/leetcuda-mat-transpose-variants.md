# mat-transpose · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-95157"></a> `mat_transpose_f32_col2row_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L22)

<a id="row-8-5e332"></a> `mat_transpose_f32_row2col_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L33)

<a id="row-9-a1d1f"></a> `mat_transpose_f32x4_col2row_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L43)

<a id="row-10-b0a03"></a> `mat_transpose_f32x4_row2col_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L59)

<a id="row-16-8a523"></a> `mat_transpose_cute_row2col_reg` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L393)

<a id="row-17-4ea9c"></a> `mat_transpose_cute_col2row_reg` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L392)

<a id="row-18-8623a"></a> `mat_transpose_cute_col_smem` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L394)

<a id="row-19-06102"></a> `mat_transpose_cute_row_smem` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L395)

<a id="row-20-e3036"></a> `mat_transpose_cute_col_smem_swizzled` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L396)

<a id="row-21-2a974"></a> `mat_transpose_cute_row_smem_swizzled` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L397)

<a id="row-22-1cb6b"></a> `mat_transpose_cute_row_cvectorized` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L398)

<a id="row-23-de79b"></a> `mat_transpose_cute_row_cvectorized_swizzled` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L400)

<a id="row-24-ca122"></a> `mat_transpose_cute_row_rvectorized` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L399)

<a id="row-25-e2e8c"></a> `mat_transpose_cute_row_rvectorized_swizzled` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/mat_transpose.cu#L402)

### M=1024, N=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-43-f98ec"></a> `out_original` | 13.2229 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L43) |
| <a id="row-44-7e54d"></a> `out_f32_col2row` | 37.3421 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L44) |
| <a id="row-45-5f0ff"></a> `out_f32_row2col` | 20.3092 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L45) |
| <a id="row-46-62023"></a> `(见原行)` | 17.6284 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L46) |
| <a id="row-47-62023"></a> `(见原行)` | 17.7071 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L47) |
| <a id="row-48-e6d50"></a> `out_f32_diagnonal` | 13.6201 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L48) |
| <a id="row-49-343d6"></a> `out_f32x4_col2row` | 36.7358 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L49) |
| <a id="row-50-09ed6"></a> `out_f32x4_row2col` | 18.8463 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L50) |
| <a id="row-51-62023"></a> `(见原行)` | 18.929 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L51) |
| <a id="row-52-62023"></a> `(见原行)` | 10.2468 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L52) |
| <a id="row-53-62023"></a> `(见原行)` | 10.2761 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L53) |
| <a id="row-54-62023"></a> `(见原行)` | 11.5533 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L54) |
| <a id="row-55-62023"></a> `(见原行)` | 10.365 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L55) |
| <a id="row-56-62023"></a> `(见原行)` | 10.4506 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L56) |
| <a id="row-57-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 15.8684 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L57) |
| <a id="row-58-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 13.0258 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L58) |
| <a id="row-59-3f09e"></a> `out_mat_transpose_cute_col_smem` | 14.2538 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L59) |
| <a id="row-60-12a73"></a> `out_mat_transpose_cute_row_smem` | 13.1359 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L60) |
| <a id="row-61-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 13.9878 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L61) |
| <a id="row-62-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 12.8574 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L62) |
| <a id="row-63-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 12.341 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L63) |
| <a id="row-64-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 10.3605 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L64) |
| <a id="row-65-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 11.4772 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L65) |
| <a id="row-66-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 10.3767 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L66) |
| <a id="row-67-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 10.8717 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L67) |

### M=1024, N=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-73-f98ec"></a> `out_original` | 23.7472 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L73) |
| <a id="row-74-7e54d"></a> `out_f32_col2row` | 71.4941 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L74) |
| <a id="row-75-5f0ff"></a> `out_f32_row2col` | 38.0578 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L75) |
| <a id="row-76-62023"></a> `(见原行)` | 34.0288 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L76) |
| <a id="row-77-62023"></a> `(见原行)` | 33.8583 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L77) |
| <a id="row-78-343d6"></a> `out_f32x4_col2row` | 69.2494 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L78) |
| <a id="row-79-09ed6"></a> `out_f32x4_row2col` | 36.6173 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L79) |
| <a id="row-80-62023"></a> `(见原行)` | 35.923 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L80) |
| <a id="row-81-62023"></a> `(见原行)` | 22.5911 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L81) |
| <a id="row-82-62023"></a> `(见原行)` | 22.2459 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L82) |
| <a id="row-83-62023"></a> `(见原行)` | 22.9306 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L83) |
| <a id="row-84-62023"></a> `(见原行)` | 22.2778 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L84) |
| <a id="row-85-62023"></a> `(见原行)` | 22.7635 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L85) |
| <a id="row-86-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 30.7429 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L86) |
| <a id="row-87-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 24.1396 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L87) |
| <a id="row-88-3f09e"></a> `out_mat_transpose_cute_col_smem` | 26.8424 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L88) |
| <a id="row-89-12a73"></a> `out_mat_transpose_cute_row_smem` | 24.1106 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L89) |
| <a id="row-90-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 26.2156 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L90) |
| <a id="row-91-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 23.9081 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L91) |
| <a id="row-92-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 23.3884 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L92) |
| <a id="row-93-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 22.1329 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L93) |
| <a id="row-94-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 23.0226 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L94) |
| <a id="row-95-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 22.2428 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L95) |
| <a id="row-96-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 22.5878 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L96) |

### M=1024, N=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-102-f98ec"></a> `out_original` | 43.9262 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L102) |
| <a id="row-103-7e54d"></a> `out_f32_col2row` | 125.89 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L103) |
| <a id="row-104-5f0ff"></a> `out_f32_row2col` | 71.5864 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L104) |
| <a id="row-105-62023"></a> `(见原行)` | 67.827 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L105) |
| <a id="row-106-62023"></a> `(见原行)` | 66.5169 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L106) |
| <a id="row-107-343d6"></a> `out_f32x4_col2row` | 132.679 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L107) |
| <a id="row-108-09ed6"></a> `out_f32x4_row2col` | 72.248 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L108) |
| <a id="row-109-62023"></a> `(见原行)` | 68.6572 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L109) |
| <a id="row-110-62023"></a> `(见原行)` | 42.9139 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L110) |
| <a id="row-111-62023"></a> `(见原行)` | 42.8615 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L111) |
| <a id="row-112-62023"></a> `(见原行)` | 43.3726 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L112) |
| <a id="row-113-62023"></a> `(见原行)` | 43.02 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L113) |
| <a id="row-114-62023"></a> `(见原行)` | 43.2308 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L114) |
| <a id="row-115-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 68.5782 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L115) |
| <a id="row-116-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 47.6544 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L116) |
| <a id="row-117-3f09e"></a> `out_mat_transpose_cute_col_smem` | 54.5027 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L117) |
| <a id="row-118-12a73"></a> `out_mat_transpose_cute_row_smem` | 47.0352 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L118) |
| <a id="row-119-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 51.8062 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L119) |
| <a id="row-120-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 46.375 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L120) |
| <a id="row-121-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 45.5248 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L121) |
| <a id="row-122-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 42.6607 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L122) |
| <a id="row-123-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 44.7631 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L123) |
| <a id="row-124-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 42.6757 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L124) |
| <a id="row-125-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 43.0853 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L125) |

### M=1024, N=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-131-f98ec"></a> `out_original` | 84.7819 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L131) |
| <a id="row-132-7e54d"></a> `out_f32_col2row` | 250.587 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L132) |
| <a id="row-133-5f0ff"></a> `out_f32_row2col` | 145.585 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L133) |
| <a id="row-134-62023"></a> `(见原行)` | 135.909 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L134) |
| <a id="row-135-62023"></a> `(见原行)` | 132.597 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L135) |
| <a id="row-136-343d6"></a> `out_f32x4_col2row` | 264.552 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L136) |
| <a id="row-137-09ed6"></a> `out_f32x4_row2col` | 165.657 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L137) |
| <a id="row-138-62023"></a> `(见原行)` | 134.581 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L138) |
| <a id="row-139-62023"></a> `(见原行)` | 84.5978 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L139) |
| <a id="row-140-62023"></a> `(见原行)` | 87.2388 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L140) |
| <a id="row-141-62023"></a> `(见原行)` | 84.0066 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L141) |
| <a id="row-142-62023"></a> `(见原行)` | 87.3303 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L142) |
| <a id="row-143-62023"></a> `(见原行)` | 83.9832 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L143) |
| <a id="row-144-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 131.306 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L144) |
| <a id="row-145-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 92.3397 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L145) |
| <a id="row-146-3f09e"></a> `out_mat_transpose_cute_col_smem` | 106.459 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L146) |
| <a id="row-147-12a73"></a> `out_mat_transpose_cute_row_smem` | 91.5997 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L147) |
| <a id="row-148-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 103.602 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L148) |
| <a id="row-149-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 90.1282 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L149) |
| <a id="row-150-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 91.2209 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L150) |
| <a id="row-151-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 83.1406 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L151) |
| <a id="row-152-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 89.8747 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L152) |
| <a id="row-153-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 83.1861 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L153) |
| <a id="row-154-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 83.8292 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L154) |

### M=2048, N=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-160-f98ec"></a> `out_original` | 23.9177 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L160) |
| <a id="row-161-7e54d"></a> `out_f32_col2row` | 65.6879 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L161) |
| <a id="row-162-5f0ff"></a> `out_f32_row2col` | 37.1199 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L162) |
| <a id="row-163-62023"></a> `(见原行)` | 32.644 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L163) |
| <a id="row-164-62023"></a> `(见原行)` | 32.4574 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L164) |
| <a id="row-165-343d6"></a> `out_f32x4_col2row` | 69.3622 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L165) |
| <a id="row-166-09ed6"></a> `out_f32x4_row2col` | 37.5934 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L166) |
| <a id="row-167-62023"></a> `(见原行)` | 35.9941 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L167) |
| <a id="row-168-62023"></a> `(见原行)` | 22.4841 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L168) |
| <a id="row-169-62023"></a> `(见原行)` | 22.3103 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L169) |
| <a id="row-170-62023"></a> `(见原行)` | 23.1087 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L170) |
| <a id="row-171-62023"></a> `(见原行)` | 22.3622 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L171) |
| <a id="row-172-62023"></a> `(见原行)` | 22.8918 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L172) |
| <a id="row-173-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 30.0956 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L173) |
| <a id="row-174-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 25.1095 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L174) |
| <a id="row-175-3f09e"></a> `out_mat_transpose_cute_col_smem` | 28.0211 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L175) |
| <a id="row-176-12a73"></a> `out_mat_transpose_cute_row_smem` | 24.9417 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L176) |
| <a id="row-177-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 27.2908 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L177) |
| <a id="row-178-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 24.5619 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L178) |
| <a id="row-179-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 23.7634 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L179) |
| <a id="row-180-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 22.2049 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L180) |
| <a id="row-181-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 23.4466 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L181) |
| <a id="row-182-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 22.3682 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L182) |
| <a id="row-183-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 22.5866 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L183) |

### M=2048, N=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-189-f98ec"></a> `out_original` | 44.2276 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L189) |
| <a id="row-190-7e54d"></a> `out_f32_col2row` | 125.62 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L190) |
| <a id="row-191-5f0ff"></a> `out_f32_row2col` | 76.7691 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L191) |
| <a id="row-192-62023"></a> `(见原行)` | 67.4102 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L192) |
| <a id="row-193-62023"></a> `(见原行)` | 65.1431 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L193) |
| <a id="row-194-e6d50"></a> `out_f32_diagnonal` | 51.8737 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L194) |
| <a id="row-195-343d6"></a> `out_f32x4_col2row` | 132.913 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L195) |
| <a id="row-196-09ed6"></a> `out_f32x4_row2col` | 72.9856 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L196) |
| <a id="row-197-62023"></a> `(见原行)` | 69.0882 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L197) |
| <a id="row-198-62023"></a> `(见原行)` | 42.7906 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L198) |
| <a id="row-199-62023"></a> `(见原行)` | 42.7966 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L199) |
| <a id="row-200-62023"></a> `(见原行)` | 43.6447 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L200) |
| <a id="row-201-62023"></a> `(见原行)` | 42.9354 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L201) |
| <a id="row-202-62023"></a> `(见原行)` | 43.3941 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L202) |
| <a id="row-203-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 65.5711 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L203) |
| <a id="row-204-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 50.2987 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L204) |
| <a id="row-205-3f09e"></a> `out_mat_transpose_cute_col_smem` | 56.4482 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L205) |
| <a id="row-206-12a73"></a> `out_mat_transpose_cute_row_smem` | 49.1271 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L206) |
| <a id="row-207-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 54.5607 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L207) |
| <a id="row-208-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 48.465 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L208) |
| <a id="row-209-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 46.6394 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L209) |
| <a id="row-210-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 42.9423 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L210) |
| <a id="row-211-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 46.2918 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L211) |
| <a id="row-212-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 43.026 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L212) |
| <a id="row-213-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 43.5488 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L213) |

### M=2048, N=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-219-f98ec"></a> `out_original` | 84.6758 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L219) |
| <a id="row-220-7e54d"></a> `out_f32_col2row` | 249.703 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L220) |
| <a id="row-221-5f0ff"></a> `out_f32_row2col` | 150.557 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L221) |
| <a id="row-222-62023"></a> `(见原行)` | 133.36 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L222) |
| <a id="row-223-62023"></a> `(见原行)` | 131.279 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L223) |
| <a id="row-224-343d6"></a> `out_f32x4_col2row` | 264.835 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L224) |
| <a id="row-225-09ed6"></a> `out_f32x4_row2col` | 159.274 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L225) |
| <a id="row-226-62023"></a> `(见原行)` | 136.931 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L226) |
| <a id="row-227-62023"></a> `(见原行)` | 89.262 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L227) |
| <a id="row-228-62023"></a> `(见原行)` | 90.9274 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L228) |
| <a id="row-229-62023"></a> `(见原行)` | 85.9158 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L229) |
| <a id="row-230-62023"></a> `(见原行)` | 91.177 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L230) |
| <a id="row-231-62023"></a> `(见原行)` | 86.3278 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L231) |
| <a id="row-232-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 129.098 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L232) |
| <a id="row-233-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 97.4903 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L233) |
| <a id="row-234-3f09e"></a> `out_mat_transpose_cute_col_smem` | 110.35 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L234) |
| <a id="row-235-12a73"></a> `out_mat_transpose_cute_row_smem` | 96.5972 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L235) |
| <a id="row-236-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 108.057 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L236) |
| <a id="row-237-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 95.0782 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L237) |
| <a id="row-238-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 90.9231 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L238) |
| <a id="row-239-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 83.2059 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L239) |
| <a id="row-240-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 90.0803 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L240) |
| <a id="row-241-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 83.3616 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L241) |
| <a id="row-242-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 84.0175 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L242) |

### M=2048, N=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-248-f98ec"></a> `out_original` | 166.313 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L248) |
| <a id="row-249-7e54d"></a> `out_f32_col2row` | 502.844 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L249) |
| <a id="row-250-5f0ff"></a> `out_f32_row2col` | 323.362 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L250) |
| <a id="row-251-62023"></a> `(见原行)` | 274.949 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L251) |
| <a id="row-252-62023"></a> `(见原行)` | 262.186 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L252) |
| <a id="row-253-343d6"></a> `out_f32x4_col2row` | 513.921 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L253) |
| <a id="row-254-09ed6"></a> `out_f32x4_row2col` | 378.789 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L254) |
| <a id="row-255-62023"></a> `(见原行)` | 261.781 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L255) |
| <a id="row-256-62023"></a> `(见原行)` | 168.879 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L256) |
| <a id="row-257-62023"></a> `(见原行)` | 176.322 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L257) |
| <a id="row-258-62023"></a> `(见原行)` | 169.288 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L258) |
| <a id="row-259-62023"></a> `(见原行)` | 176.518 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L259) |
| <a id="row-260-62023"></a> `(见原行)` | 166.092 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L260) |
| <a id="row-261-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 259.827 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L261) |
| <a id="row-262-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 195.443 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L262) |
| <a id="row-263-3f09e"></a> `out_mat_transpose_cute_col_smem` | 219.64 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L263) |
| <a id="row-264-12a73"></a> `out_mat_transpose_cute_row_smem` | 194.382 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L264) |
| <a id="row-265-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 213.282 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L265) |
| <a id="row-266-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 191.201 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L266) |
| <a id="row-267-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 192.859 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L267) |
| <a id="row-268-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 164.195 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L268) |
| <a id="row-269-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 191.161 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L269) |
| <a id="row-270-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 164.451 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L270) |
| <a id="row-271-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 165.373 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L271) |

### M=4096, N=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-277-f98ec"></a> `out_original` | 44.2123 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L277) |
| <a id="row-278-7e54d"></a> `out_f32_col2row` | 126.968 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L278) |
| <a id="row-279-5f0ff"></a> `out_f32_row2col` | 79.4296 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L279) |
| <a id="row-280-62023"></a> `(见原行)` | 63.3068 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L280) |
| <a id="row-281-62023"></a> `(见原行)` | 62.6495 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L281) |
| <a id="row-282-343d6"></a> `out_f32x4_col2row` | 132.694 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L282) |
| <a id="row-283-09ed6"></a> `out_f32x4_row2col` | 74.0914 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L283) |
| <a id="row-284-62023"></a> `(见原行)` | 70.3292 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L284) |
| <a id="row-285-62023"></a> `(见原行)` | 42.8143 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L285) |
| <a id="row-286-62023"></a> `(见原行)` | 42.8569 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L286) |
| <a id="row-287-62023"></a> `(见原行)` | 43.5371 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L287) |
| <a id="row-288-62023"></a> `(见原行)` | 42.886 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L288) |
| <a id="row-289-62023"></a> `(见原行)` | 43.1695 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L289) |
| <a id="row-290-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 64.1971 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L290) |
| <a id="row-291-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 59.2482 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L291) |
| <a id="row-292-3f09e"></a> `out_mat_transpose_cute_col_smem` | 61.2225 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L292) |
| <a id="row-293-12a73"></a> `out_mat_transpose_cute_row_smem` | 58.1899 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L293) |
| <a id="row-294-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 60.06 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L294) |
| <a id="row-295-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 58.001 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L295) |
| <a id="row-296-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 48.6176 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L296) |
| <a id="row-297-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 42.5796 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L297) |
| <a id="row-298-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 48.2001 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L298) |
| <a id="row-299-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 42.6884 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L299) |
| <a id="row-300-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 42.9003 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L300) |

### M=4096, N=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-306-f98ec"></a> `out_original` | 84.6865 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L306) |
| <a id="row-307-7e54d"></a> `out_f32_col2row` | 251.452 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L307) |
| <a id="row-308-5f0ff"></a> `out_f32_row2col` | 167.409 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L308) |
| <a id="row-309-62023"></a> `(见原行)` | 127.913 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L309) |
| <a id="row-310-62023"></a> `(见原行)` | 125.239 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L310) |
| <a id="row-311-343d6"></a> `out_f32x4_col2row` | 266.574 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L311) |
| <a id="row-312-09ed6"></a> `out_f32x4_row2col` | 156.984 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L312) |
| <a id="row-313-62023"></a> `(见原行)` | 136.833 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L313) |
| <a id="row-314-62023"></a> `(见原行)` | 87.1105 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L314) |
| <a id="row-315-62023"></a> `(见原行)` | 87.2233 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L315) |
| <a id="row-316-62023"></a> `(见原行)` | 86.1971 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L316) |
| <a id="row-317-62023"></a> `(见原行)` | 87.3191 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L317) |
| <a id="row-318-62023"></a> `(见原行)` | 86.0069 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L318) |
| <a id="row-319-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 122.74 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L319) |
| <a id="row-320-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 123.45 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L320) |
| <a id="row-321-3f09e"></a> `out_mat_transpose_cute_col_smem` | 126.038 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L321) |
| <a id="row-322-12a73"></a> `out_mat_transpose_cute_row_smem` | 121.791 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L322) |
| <a id="row-323-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 125.396 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L323) |
| <a id="row-324-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 121.334 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L324) |
| <a id="row-325-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 97.7542 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L325) |
| <a id="row-326-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 83.092 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L326) |
| <a id="row-327-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 97.2185 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L327) |
| <a id="row-328-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 83.3364 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L328) |
| <a id="row-329-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 84.0757 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L329) |

### M=4096, N=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-335-f98ec"></a> `out_original` | 166.183 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L335) |
| <a id="row-336-7e54d"></a> `out_f32_col2row` | 500.98 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L336) |
| <a id="row-337-5f0ff"></a> `out_f32_row2col` | 355.352 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L337) |
| <a id="row-338-62023"></a> `(见原行)` | 270.608 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L338) |
| <a id="row-339-62023"></a> `(见原行)` | 258.616 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L339) |
| <a id="row-340-e6d50"></a> `out_f32_diagnonal` | 266.171 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L340) |
| <a id="row-341-343d6"></a> `out_f32x4_col2row` | 511.779 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L341) |
| <a id="row-342-09ed6"></a> `out_f32x4_row2col` | 315.684 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L342) |
| <a id="row-343-62023"></a> `(见原行)` | 266.528 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L343) |
| <a id="row-344-62023"></a> `(见原行)` | 170.103 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L344) |
| <a id="row-345-62023"></a> `(见原行)` | 171.63 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L345) |
| <a id="row-346-62023"></a> `(见原行)` | 167.999 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L346) |
| <a id="row-347-62023"></a> `(见原行)` | 171.838 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L347) |
| <a id="row-348-62023"></a> `(见原行)` | 168.008 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L348) |
| <a id="row-349-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 261.879 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L349) |
| <a id="row-350-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 245.769 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L350) |
| <a id="row-351-3f09e"></a> `out_mat_transpose_cute_col_smem` | 253.477 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L351) |
| <a id="row-352-12a73"></a> `out_mat_transpose_cute_row_smem` | 243.403 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L352) |
| <a id="row-353-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 252.434 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L353) |
| <a id="row-354-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 242.393 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L354) |
| <a id="row-355-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 197.016 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L355) |
| <a id="row-356-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 165.379 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L356) |
| <a id="row-357-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 196.009 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L357) |
| <a id="row-358-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 165.575 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L358) |
| <a id="row-359-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 166.979 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L359) |

### M=4096, N=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-365-f98ec"></a> `out_original` | 328.288 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L365) |
| <a id="row-366-7e54d"></a> `out_f32_col2row` | 1021.61 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L366) |
| <a id="row-367-5f0ff"></a> `out_f32_row2col` | 720.632 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L367) |
| <a id="row-368-62023"></a> `(见原行)` | 531.317 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L368) |
| <a id="row-369-62023"></a> `(见原行)` | 529.357 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L369) |
| <a id="row-370-343d6"></a> `out_f32x4_col2row` | 1031.65 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L370) |
| <a id="row-371-09ed6"></a> `out_f32x4_row2col` | 801.129 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L371) |
| <a id="row-372-62023"></a> `(见原行)` | 535.375 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L372) |
| <a id="row-373-62023"></a> `(见原行)` | 343.267 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L373) |
| <a id="row-374-62023"></a> `(见原行)` | 359.098 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L374) |
| <a id="row-375-62023"></a> `(见原行)` | 335.563 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L375) |
| <a id="row-376-62023"></a> `(见原行)` | 359.328 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L376) |
| <a id="row-377-62023"></a> `(见原行)` | 334.999 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L377) |
| <a id="row-378-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 541.761 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L378) |
| <a id="row-379-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 483.996 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L379) |
| <a id="row-380-3f09e"></a> `out_mat_transpose_cute_col_smem` | 499.52 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L380) |
| <a id="row-381-12a73"></a> `out_mat_transpose_cute_row_smem` | 480.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L381) |
| <a id="row-382-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 494.599 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L382) |
| <a id="row-383-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 479.254 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L383) |
| <a id="row-384-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 421.328 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L384) |
| <a id="row-385-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 327.646 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L385) |
| <a id="row-386-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 418.895 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L386) |
| <a id="row-387-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 327.55 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L387) |
| <a id="row-388-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 331.025 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L388) |

### M=8192, N=1024

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-394-f98ec"></a> `out_original` | 84.6617 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L394) |
| <a id="row-395-7e54d"></a> `out_f32_col2row` | 252.078 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L395) |
| <a id="row-396-5f0ff"></a> `out_f32_row2col` | 183.543 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L396) |
| <a id="row-397-62023"></a> `(见原行)` | 125.945 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L397) |
| <a id="row-398-62023"></a> `(见原行)` | 125.633 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L398) |
| <a id="row-399-343d6"></a> `out_f32x4_col2row` | 270.446 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L399) |
| <a id="row-400-09ed6"></a> `out_f32x4_row2col` | 165.684 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L400) |
| <a id="row-401-62023"></a> `(见原行)` | 135.874 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L401) |
| <a id="row-402-62023"></a> `(见原行)` | 85.7244 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L402) |
| <a id="row-403-62023"></a> `(见原行)` | 86.6175 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L403) |
| <a id="row-404-62023"></a> `(见原行)` | 85.0351 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L404) |
| <a id="row-405-62023"></a> `(见原行)` | 86.6499 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L405) |
| <a id="row-406-62023"></a> `(见原行)` | 84.6939 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L406) |
| <a id="row-407-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 124.777 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L407) |
| <a id="row-408-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 119.486 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L408) |
| <a id="row-409-3f09e"></a> `out_mat_transpose_cute_col_smem` | 120.47 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L409) |
| <a id="row-410-12a73"></a> `out_mat_transpose_cute_row_smem` | 119.312 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L410) |
| <a id="row-411-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 119.807 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L411) |
| <a id="row-412-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 119.15 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L412) |
| <a id="row-413-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 108.274 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L413) |
| <a id="row-414-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 83.2615 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L414) |
| <a id="row-415-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 108.203 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L415) |
| <a id="row-416-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 83.4229 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L416) |
| <a id="row-417-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 83.7104 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L417) |

### M=8192, N=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-423-f98ec"></a> `out_original` | 166.27 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L423) |
| <a id="row-424-7e54d"></a> `out_f32_col2row` | 504.671 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L424) |
| <a id="row-425-5f0ff"></a> `out_f32_row2col` | 399.586 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L425) |
| <a id="row-426-62023"></a> `(见原行)` | 261.845 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L426) |
| <a id="row-427-62023"></a> `(见原行)` | 254.055 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L427) |
| <a id="row-428-343d6"></a> `out_f32x4_col2row` | 514.822 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L428) |
| <a id="row-429-09ed6"></a> `out_f32x4_row2col` | 355.435 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L429) |
| <a id="row-430-62023"></a> `(见原行)` | 266.028 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L430) |
| <a id="row-431-62023"></a> `(见原行)` | 169.362 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L431) |
| <a id="row-432-62023"></a> `(见原行)` | 171.577 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L432) |
| <a id="row-433-62023"></a> `(见原行)` | 167.174 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L433) |
| <a id="row-434-62023"></a> `(见原行)` | 171.864 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L434) |
| <a id="row-435-62023"></a> `(见原行)` | 166.551 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L435) |
| <a id="row-436-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 249.043 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L436) |
| <a id="row-437-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 248.845 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L437) |
| <a id="row-438-3f09e"></a> `out_mat_transpose_cute_col_smem` | 250.503 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L438) |
| <a id="row-439-12a73"></a> `out_mat_transpose_cute_row_smem` | 248.375 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L439) |
| <a id="row-440-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 250.64 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L440) |
| <a id="row-441-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 247.88 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L441) |
| <a id="row-442-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 222.119 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L442) |
| <a id="row-443-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 164.548 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L443) |
| <a id="row-444-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 222.73 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L444) |
| <a id="row-445-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 164.804 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L445) |
| <a id="row-446-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 165.562 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L446) |

### M=8192, N=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-452-f98ec"></a> `out_original` | 328.553 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L452) |
| <a id="row-453-7e54d"></a> `out_f32_col2row` | 1027.72 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L453) |
| <a id="row-454-5f0ff"></a> `out_f32_row2col` | 827.464 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L454) |
| <a id="row-455-62023"></a> `(见原行)` | 523.901 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L455) |
| <a id="row-456-62023"></a> `(见原行)` | 532.61 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L456) |
| <a id="row-457-343d6"></a> `out_f32x4_col2row` | 1027.64 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L457) |
| <a id="row-458-09ed6"></a> `out_f32x4_row2col` | 733.952 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L458) |
| <a id="row-459-62023"></a> `(见原行)` | 531.768 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L459) |
| <a id="row-460-62023"></a> `(见原行)` | 339.592 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L460) |
| <a id="row-461-62023"></a> `(见原行)` | 353.765 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L461) |
| <a id="row-462-62023"></a> `(见原行)` | 336.858 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L462) |
| <a id="row-463-62023"></a> `(见原行)` | 353.922 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L463) |
| <a id="row-464-62023"></a> `(见原行)` | 332.087 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L464) |
| <a id="row-465-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 535.611 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L465) |
| <a id="row-466-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 505.65 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L466) |
| <a id="row-467-3f09e"></a> `out_mat_transpose_cute_col_smem` | 510.27 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L467) |
| <a id="row-468-12a73"></a> `out_mat_transpose_cute_row_smem` | 504.103 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L468) |
| <a id="row-469-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 509.995 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L469) |
| <a id="row-470-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 503.479 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L470) |
| <a id="row-471-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 447.234 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L471) |
| <a id="row-472-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 330.808 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L472) |
| <a id="row-473-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 448.537 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L473) |
| <a id="row-474-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 330.745 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L474) |
| <a id="row-475-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 332.931 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L475) |

### M=8192, N=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-481-f98ec"></a> `out_original` | 653.265 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L481) |
| <a id="row-482-7e54d"></a> `out_f32_col2row` | 2062.67 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L482) |
| <a id="row-483-5f0ff"></a> `out_f32_row2col` | 1633.85 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L483) |
| <a id="row-484-62023"></a> `(见原行)` | 1065.45 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L484) |
| <a id="row-485-62023"></a> `(见原行)` | 1066.57 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L485) |
| <a id="row-486-e6d50"></a> `out_f32_diagnonal` | 1118.63 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L486) |
| <a id="row-487-343d6"></a> `out_f32x4_col2row` | 2067.05 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L487) |
| <a id="row-488-09ed6"></a> `out_f32x4_row2col` | 1672.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L488) |
| <a id="row-489-62023"></a> `(见原行)` | 1061.97 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L489) |
| <a id="row-490-62023"></a> `(见原行)` | 697.531 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L490) |
| <a id="row-491-62023"></a> `(见原行)` | 753.257 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L491) |
| <a id="row-492-62023"></a> `(见原行)` | 668.907 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L492) |
| <a id="row-493-62023"></a> `(见原行)` | 753.671 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L493) |
| <a id="row-494-62023"></a> `(见原行)` | 665.644 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L494) |
| <a id="row-495-ed31e"></a> `out_mat_transpose_cute_col2row_reg` | 1041.57 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L495) |
| <a id="row-496-d0421"></a> `out_mat_transpose_cute_row2col_reg` | 986.228 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L496) |
| <a id="row-497-3f09e"></a> `out_mat_transpose_cute_col_smem` | 1013.31 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L497) |
| <a id="row-498-12a73"></a> `out_mat_transpose_cute_row_smem` | 983.865 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L498) |
| <a id="row-499-fd2e5"></a> `out_mat_transpose_cute_col_smem_swizzled` | 1005.88 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L499) |
| <a id="row-500-19e49"></a> `out_mat_transpose_cute_row_smem_swizzled` | 983.012 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L500) |
| <a id="row-501-38f52"></a> `out_mat_transpose_cute_row_cvectorized` | 903.836 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L501) |
| <a id="row-502-26bbd"></a> `out_mat_transpose_cute_row_rvectorized` | 653.748 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L502) |
| <a id="row-503-b202b"></a> `out_mat_transpose_cute_row_cvectorized_swizzled` | 908.147 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L503) |
| <a id="row-504-c7fce"></a> `out_mat_transpose_cute_row_rvectorized_swizzled` | 653.946 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L504) |
| <a id="row-505-242e0"></a> `out_mat_transpose_cute_row_rvectorized_swizzled_optimized` | 657.549 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L505) |

[返回mat-transpose 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
