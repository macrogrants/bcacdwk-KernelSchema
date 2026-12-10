# sgemm · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-22-a2f33"></a> `sgemm_naive_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.cu#L21)

<a id="row-23-a26ad"></a> `sgemm_sliced_k_f32_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.cu#L42)

<a id="row-24-f1fea"></a> `sgemm_t_8x8_sliced_k_f32x4_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.cu#L96)

<a id="row-25-9fb3e"></a> `sgemm_t_8x8_sliced_k_f32x4_bcf_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.cu#L172)

<a id="row-26-a22ad"></a> `sgemm_t_8x8_sliced_k_f32x4_bcf_dbuf_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.cu#L350)

<a id="row-27-70d0c"></a> `sgemm_t_8x8_sliced_k16_f32x4_bcf_dbuf_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_async.cu#L276)

<a id="row-27-8d68c"></a> `k16` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_async.cu#L843)

<a id="row-28-1ef12"></a> `sgemm_t_8x8_sliced_k16_f32x4_bcf_dbuf_async_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm_async.cu#L399)

<a id="row-29-47950"></a> `sgemm_wmma_m16n16k8_mma4x2_warp2x4_stages` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/sgemm.cu#L733)

### M=4096, N=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-168-62023"></a> `(见原行)` | 2428.98 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L168) |
| <a id="row-169-62023"></a> `(见原行)` | 2112.82 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L169) |
| <a id="row-170-62023"></a> `(见原行)` | 1877.71 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L170) |
| <a id="row-171-62023"></a> `(见原行)` | 2229.02 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L171) |
| <a id="row-174-62023"></a> `(见原行)` | 2035.93 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L174) |
| <a id="row-175-62023"></a> `(见原行)` | 1670.31 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L175) |
| <a id="row-176-62023"></a> `(见原行)` | 1820.37 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L176) |
| <a id="row-177-62023"></a> `(见原行)` | 1646.14 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L177) |
| <a id="row-178-62023"></a> `(见原行)` | 2027.68 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L178) |
| <a id="row-179-62023"></a> `(见原行)` | 1640.32 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L179) |
| <a id="row-180-62023"></a> `(见原行)` | 1807.36 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L180) |
| <a id="row-181-62023"></a> `(见原行)` | 1627.85 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L181) |
| <a id="row-182-62023"></a> `(见原行)` | 7086.37 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L182) |

### M=4096, N=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-186-62023"></a> `(见原行)` | 4822.25 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L186) |
| <a id="row-187-62023"></a> `(见原行)` | 4319.74 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L187) |
| <a id="row-188-62023"></a> `(见原行)` | 3906.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L188) |
| <a id="row-189-62023"></a> `(见原行)` | 4850.53 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L189) |
| <a id="row-192-62023"></a> `(见原行)` | 4346.92 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L192) |
| <a id="row-193-62023"></a> `(见原行)` | 3493.31 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L193) |
| <a id="row-194-62023"></a> `(见原行)` | 3765.82 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L194) |
| <a id="row-195-62023"></a> `(见原行)` | 3599.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L195) |
| <a id="row-196-62023"></a> `(见原行)` | 4048.44 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L196) |
| <a id="row-197-62023"></a> `(见原行)` | 3320.34 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L197) |
| <a id="row-198-62023"></a> `(见原行)` | 3658.03 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L198) |
| <a id="row-199-62023"></a> `(见原行)` | 3310.15 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L199) |
| <a id="row-200-62023"></a> `(见原行)` | 2807.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L200) |

### M=4096, N=4096, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-204-62023"></a> `(见原行)` | 9974.38 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L204) |
| <a id="row-205-62023"></a> `(见原行)` | 8764.77 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L205) |
| <a id="row-206-62023"></a> `(见原行)` | 8941.77 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L206) |
| <a id="row-207-62023"></a> `(见原行)` | 7849.81 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L207) |
| <a id="row-210-62023"></a> `(见原行)` | 8627.61 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L210) |
| <a id="row-211-62023"></a> `(见原行)` | 6934.28 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L211) |
| <a id="row-212-62023"></a> `(见原行)` | 7462.02 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L212) |
| <a id="row-213-62023"></a> `(见原行)` | 6970.91 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L213) |
| <a id="row-214-62023"></a> `(见原行)` | 8261.39 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L214) |
| <a id="row-215-62023"></a> `(见原行)` | 6864.09 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L215) |
| <a id="row-216-62023"></a> `(见原行)` | 7449.32 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L216) |
| <a id="row-217-62023"></a> `(见原行)` | 6867.93 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L217) |
| <a id="row-218-62023"></a> `(见原行)` | 5459.38 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L218) |

### M=4096, N=8192, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-222-62023"></a> `(见原行)` | 4638.46 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L222) |
| <a id="row-223-62023"></a> `(见原行)` | 4083.23 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L223) |
| <a id="row-224-62023"></a> `(见原行)` | 3705.86 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L224) |
| <a id="row-225-62023"></a> `(见原行)` | 4071.26 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L225) |
| <a id="row-228-62023"></a> `(见原行)` | 3987.34 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L228) |
| <a id="row-229-62023"></a> `(见原行)` | 3204.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L229) |
| <a id="row-230-62023"></a> `(见原行)` | 3465.06 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L230) |
| <a id="row-231-62023"></a> `(见原行)` | 3179.17 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L231) |
| <a id="row-232-62023"></a> `(见原行)` | 3828.76 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L232) |
| <a id="row-233-62023"></a> `(见原行)` | 3141.66 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L233) |
| <a id="row-234-62023"></a> `(见原行)` | 3441.98 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L234) |
| <a id="row-235-62023"></a> `(见原行)` | 3152.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L235) |
| <a id="row-236-62023"></a> `(见原行)` | 2859.54 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L236) |

### M=4096, N=8192, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-240-62023"></a> `(见原行)` | 9912.54 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L240) |
| <a id="row-241-62023"></a> `(见原行)` | 8918 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L241) |
| <a id="row-242-62023"></a> `(见原行)` | 8958.08 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L242) |
| <a id="row-243-62023"></a> `(见原行)` | 7909.87 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L243) |
| <a id="row-246-62023"></a> `(见原行)` | 7893.78 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L246) |
| <a id="row-247-62023"></a> `(见原行)` | 6559.51 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L247) |
| <a id="row-248-62023"></a> `(见原行)` | 6930.26 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L248) |
| <a id="row-249-62023"></a> `(见原行)` | 6577.44 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L249) |
| <a id="row-250-62023"></a> `(见原行)` | 7675.65 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L250) |
| <a id="row-251-62023"></a> `(见原行)` | 6308.77 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L251) |
| <a id="row-252-62023"></a> `(见原行)` | 6884.34 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L252) |
| <a id="row-253-62023"></a> `(见原行)` | 6305.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L253) |
| <a id="row-254-62023"></a> `(见原行)` | 5328.73 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L254) |

### M=4096, N=8192, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-258-62023"></a> `(见原行)` | 20209.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L258) |
| <a id="row-259-62023"></a> `(见原行)` | 18037.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L259) |
| <a id="row-260-62023"></a> `(见原行)` | 18613.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L260) |
| <a id="row-261-62023"></a> `(见原行)` | 15547.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L261) |
| <a id="row-264-62023"></a> `(见原行)` | 15667.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L264) |
| <a id="row-265-62023"></a> `(见原行)` | 13191.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L265) |
| <a id="row-266-62023"></a> `(见原行)` | 13838.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L266) |
| <a id="row-267-62023"></a> `(见原行)` | 13155.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L267) |
| <a id="row-268-62023"></a> `(见原行)` | 15491.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L268) |
| <a id="row-269-62023"></a> `(见原行)` | 12808.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L269) |
| <a id="row-270-62023"></a> `(见原行)` | 13909.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L270) |
| <a id="row-271-62023"></a> `(见原行)` | 12783.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L271) |
| <a id="row-272-62023"></a> `(见原行)` | 10337.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L272) |

### M=4096, N=16384, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-276-62023"></a> `(见原行)` | 9941.31 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L276) |
| <a id="row-277-62023"></a> `(见原行)` | 9267.26 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L277) |
| <a id="row-278-62023"></a> `(见原行)` | 9232.45 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L278) |
| <a id="row-279-62023"></a> `(见原行)` | 7846.93 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L279) |
| <a id="row-282-62023"></a> `(见原行)` | 7701.04 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L282) |
| <a id="row-283-62023"></a> `(见原行)` | 6537.39 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L283) |
| <a id="row-284-62023"></a> `(见原行)` | 6712.51 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L284) |
| <a id="row-285-62023"></a> `(见原行)` | 6550.05 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L285) |
| <a id="row-286-62023"></a> `(见原行)` | 7554.65 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L286) |
| <a id="row-287-62023"></a> `(见原行)` | 6168.08 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L287) |
| <a id="row-288-62023"></a> `(见原行)` | 6722.19 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L288) |
| <a id="row-289-62023"></a> `(见原行)` | 6171.32 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L289) |
| <a id="row-290-62023"></a> `(见原行)` | 5131.01 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L290) |

### M=4096, N=16384, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-294-62023"></a> `(见原行)` | 20200 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L294) |
| <a id="row-295-62023"></a> `(见原行)` | 18534.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L295) |
| <a id="row-296-62023"></a> `(见原行)` | 18934.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L296) |
| <a id="row-297-62023"></a> `(见原行)` | 14903.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L297) |
| <a id="row-300-62023"></a> `(见原行)` | 15340.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L300) |
| <a id="row-301-62023"></a> `(见原行)` | 12950.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L301) |
| <a id="row-302-62023"></a> `(见原行)` | 13733.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L302) |
| <a id="row-303-62023"></a> `(见原行)` | 12934.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L303) |
| <a id="row-304-62023"></a> `(见原行)` | 15032.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L304) |
| <a id="row-305-62023"></a> `(见原行)` | 12349.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L305) |
| <a id="row-306-62023"></a> `(见原行)` | 13400.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L306) |
| <a id="row-307-62023"></a> `(见原行)` | 12327.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L307) |
| <a id="row-308-62023"></a> `(见原行)` | 9960.34 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L308) |

### M=4096, N=16384, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-312-62023"></a> `(见原行)` | 40228.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L312) |
| <a id="row-313-62023"></a> `(见原行)` | 39042.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L313) |
| <a id="row-314-62023"></a> `(见原行)` | 39809.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L314) |
| <a id="row-315-62023"></a> `(见原行)` | 28384.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L315) |
| <a id="row-318-62023"></a> `(见原行)` | 30070.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L318) |
| <a id="row-319-62023"></a> `(见原行)` | 26023.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L319) |
| <a id="row-320-62023"></a> `(见原行)` | 27450.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L320) |
| <a id="row-321-62023"></a> `(见原行)` | 26322.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L321) |
| <a id="row-322-62023"></a> `(见原行)` | 30098.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L322) |
| <a id="row-323-62023"></a> `(见原行)` | 24761.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L323) |
| <a id="row-324-62023"></a> `(见原行)` | 26821.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L324) |
| <a id="row-325-62023"></a> `(见原行)` | 24679.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L325) |
| <a id="row-326-62023"></a> `(见原行)` | 19584.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L326) |

### M=8192, N=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-330-62023"></a> `(见原行)` | 4644.01 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L330) |
| <a id="row-331-62023"></a> `(见原行)` | 4165.03 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L331) |
| <a id="row-332-62023"></a> `(见原行)` | 3532.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L332) |
| <a id="row-333-62023"></a> `(见原行)` | 4056.71 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L333) |
| <a id="row-336-62023"></a> `(见原行)` | 4008.39 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L336) |
| <a id="row-337-62023"></a> `(见原行)` | 3218.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L337) |
| <a id="row-338-62023"></a> `(见原行)` | 3489.04 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L338) |
| <a id="row-339-62023"></a> `(见原行)` | 3196.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L339) |
| <a id="row-340-62023"></a> `(见原行)` | 3782.25 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L340) |
| <a id="row-341-62023"></a> `(见原行)` | 3096.58 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L341) |
| <a id="row-342-62023"></a> `(见原行)` | 3394.32 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L342) |
| <a id="row-343-62023"></a> `(见原行)` | 3095.27 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L343) |
| <a id="row-344-62023"></a> `(见原行)` | 11763.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L344) |

### M=8192, N=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-348-62023"></a> `(见原行)` | 9283.57 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L348) |
| <a id="row-349-62023"></a> `(见原行)` | 8359.24 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L349) |
| <a id="row-350-62023"></a> `(见原行)` | 7494 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L350) |
| <a id="row-351-62023"></a> `(见原行)` | 7483.12 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L351) |
| <a id="row-354-62023"></a> `(见原行)` | 7942.91 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L354) |
| <a id="row-355-62023"></a> `(见原行)` | 6454.42 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L355) |
| <a id="row-356-62023"></a> `(见原行)` | 7018.26 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L356) |
| <a id="row-357-62023"></a> `(见原行)` | 6443.98 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L357) |
| <a id="row-358-62023"></a> `(见原行)` | 7723.64 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L358) |
| <a id="row-359-62023"></a> `(见原行)` | 6369.04 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L359) |
| <a id="row-360-62023"></a> `(见原行)` | 6931.54 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L360) |
| <a id="row-361-62023"></a> `(见原行)` | 6361.84 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L361) |
| <a id="row-362-62023"></a> `(见原行)` | 5284.24 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L362) |

### M=8192, N=4096, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-366-62023"></a> `(见原行)` | 19665 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L366) |
| <a id="row-367-62023"></a> `(见原行)` | 17249.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L367) |
| <a id="row-368-62023"></a> `(见原行)` | 17308.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L368) |
| <a id="row-369-62023"></a> `(见原行)` | 15012.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L369) |
| <a id="row-372-62023"></a> `(见原行)` | 15619.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L372) |
| <a id="row-373-62023"></a> `(见原行)` | 13112 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L373) |
| <a id="row-374-62023"></a> `(见原行)` | 13863.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L374) |
| <a id="row-375-62023"></a> `(见原行)` | 13018.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L375) |
| <a id="row-376-62023"></a> `(见原行)` | 15490.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L376) |
| <a id="row-377-62023"></a> `(见原行)` | 12935.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L377) |
| <a id="row-378-62023"></a> `(见原行)` | 13910.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L378) |
| <a id="row-379-62023"></a> `(见原行)` | 12875.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L379) |
| <a id="row-380-62023"></a> `(见原行)` | 10327.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L380) |

### M=8192, N=8192, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-384-62023"></a> `(见原行)` | 9005.26 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L384) |
| <a id="row-385-62023"></a> `(见原行)` | 8109.66 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L385) |
| <a id="row-386-62023"></a> `(见原行)` | 7237.08 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L386) |
| <a id="row-387-62023"></a> `(见原行)` | 7283.62 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L387) |
| <a id="row-390-62023"></a> `(见原行)` | 7638.69 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L390) |
| <a id="row-391-62023"></a> `(见原行)` | 6153.58 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L391) |
| <a id="row-392-62023"></a> `(见原行)` | 6675.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L392) |
| <a id="row-393-62023"></a> `(见原行)` | 6140.28 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L393) |
| <a id="row-394-62023"></a> `(见原行)` | 7350.25 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L394) |
| <a id="row-395-62023"></a> `(见原行)` | 6009.72 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L395) |
| <a id="row-396-62023"></a> `(见原行)` | 6560.66 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L396) |
| <a id="row-397-62023"></a> `(见原行)` | 6008.58 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L397) |
| <a id="row-398-62023"></a> `(见原行)` | 5121.44 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L398) |

### M=8192, N=8192, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-402-62023"></a> `(见原行)` | 19402.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L402) |
| <a id="row-403-62023"></a> `(见原行)` | 17217.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L403) |
| <a id="row-404-62023"></a> `(见原行)` | 17953.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L404) |
| <a id="row-405-62023"></a> `(见原行)` | 14425.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L405) |
| <a id="row-408-62023"></a> `(见原行)` | 14904.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L408) |
| <a id="row-409-62023"></a> `(见原行)` | 12515 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L409) |
| <a id="row-410-62023"></a> `(见原行)` | 13197.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L410) |
| <a id="row-411-62023"></a> `(见原行)` | 12536.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L411) |
| <a id="row-412-62023"></a> `(见原行)` | 14804.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L412) |
| <a id="row-413-62023"></a> `(见原行)` | 12125.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L413) |
| <a id="row-414-62023"></a> `(见原行)` | 13210.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L414) |
| <a id="row-415-62023"></a> `(见原行)` | 12125.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L415) |
| <a id="row-416-62023"></a> `(见原行)` | 10021.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L416) |

### M=8192, N=8192, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-420-62023"></a> `(见原行)` | 39052 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L420) |
| <a id="row-421-62023"></a> `(见原行)` | 36054.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L421) |
| <a id="row-422-62023"></a> `(见原行)` | 36423.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L422) |
| <a id="row-423-62023"></a> `(见原行)` | 28224.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L423) |
| <a id="row-426-62023"></a> `(见原行)` | 29658.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L426) |
| <a id="row-427-62023"></a> `(见原行)` | 25097 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L427) |
| <a id="row-428-62023"></a> `(见原行)` | 26671.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L428) |
| <a id="row-429-62023"></a> `(见原行)` | 25227.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L429) |
| <a id="row-430-62023"></a> `(见原行)` | 29673.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L430) |
| <a id="row-431-62023"></a> `(见原行)` | 24317.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L431) |
| <a id="row-432-62023"></a> `(见原行)` | 26414.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L432) |
| <a id="row-433-62023"></a> `(见原行)` | 24300.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L433) |
| <a id="row-434-62023"></a> `(见原行)` | 19566.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L434) |

### M=8192, N=16384, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-438-62023"></a> `(见原行)` | 19934 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L438) |
| <a id="row-439-62023"></a> `(见原行)` | 17852.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L439) |
| <a id="row-440-62023"></a> `(见原行)` | 17605.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L440) |
| <a id="row-441-62023"></a> `(见原行)` | 14664.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L441) |
| <a id="row-444-62023"></a> `(见原行)` | 14750.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L444) |
| <a id="row-445-62023"></a> `(见原行)` | 12689.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L445) |
| <a id="row-446-62023"></a> `(见原行)` | 13280.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L446) |
| <a id="row-447-62023"></a> `(见原行)` | 12782.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L447) |
| <a id="row-448-62023"></a> `(见原行)` | 14661.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L448) |
| <a id="row-449-62023"></a> `(见原行)` | 11992.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L449) |
| <a id="row-450-62023"></a> `(见原行)` | 13031.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L450) |
| <a id="row-451-62023"></a> `(见原行)` | 11963.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L451) |
| <a id="row-452-62023"></a> `(见原行)` | 9859.82 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L452) |

### M=8192, N=16384, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-456-62023"></a> `(见原行)` | 40032.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L456) |
| <a id="row-457-62023"></a> `(见原行)` | 39523.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L457) |
| <a id="row-458-62023"></a> `(见原行)` | 37595.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L458) |
| <a id="row-459-62023"></a> `(见原行)` | 27830.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L459) |
| <a id="row-462-62023"></a> `(见原行)` | 29307.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L462) |
| <a id="row-463-62023"></a> `(见原行)` | 25279 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L463) |
| <a id="row-464-62023"></a> `(见原行)` | 27315.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L464) |
| <a id="row-465-62023"></a> `(见原行)` | 25588.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L465) |
| <a id="row-466-62023"></a> `(见原行)` | 29270.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L466) |
| <a id="row-467-62023"></a> `(见原行)` | 23817.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L467) |
| <a id="row-468-62023"></a> `(见原行)` | 26000.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L468) |
| <a id="row-469-62023"></a> `(见原行)` | 23872.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L469) |
| <a id="row-470-62023"></a> `(见原行)` | 19243.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L470) |

### M=8192, N=16384, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-474-62023"></a> `(见原行)` | 81307 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L474) |
| <a id="row-475-62023"></a> `(见原行)` | 75782.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L475) |
| <a id="row-476-62023"></a> `(见原行)` | 75566.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L476) |
| <a id="row-477-62023"></a> `(见原行)` | 56421.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L477) |
| <a id="row-480-62023"></a> `(见原行)` | 58457.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L480) |
| <a id="row-481-62023"></a> `(见原行)` | 51364.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L481) |
| <a id="row-482-62023"></a> `(见原行)` | 53868.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L482) |
| <a id="row-483-62023"></a> `(见原行)` | 51223.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L483) |
| <a id="row-484-62023"></a> `(见原行)` | 58324.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L484) |
| <a id="row-485-62023"></a> `(见原行)` | 47857.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L485) |
| <a id="row-486-62023"></a> `(见原行)` | 51814.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L486) |
| <a id="row-487-62023"></a> `(见原行)` | 47761.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L487) |
| <a id="row-488-62023"></a> `(见原行)` | 38088.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L488) |

### M=16384, N=4096, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-492-62023"></a> `(见原行)` | 9190.84 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L492) |
| <a id="row-493-62023"></a> `(见原行)` | 8345.41 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L493) |
| <a id="row-494-62023"></a> `(见原行)` | 7679.96 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L494) |
| <a id="row-495-62023"></a> `(见原行)` | 7500.53 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L495) |
| <a id="row-498-62023"></a> `(见原行)` | 7968.23 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L498) |
| <a id="row-499-62023"></a> `(见原行)` | 6254.51 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L499) |
| <a id="row-500-62023"></a> `(见原行)` | 6782.46 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L500) |
| <a id="row-501-62023"></a> `(见原行)` | 6247.97 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L501) |
| <a id="row-502-62023"></a> `(见原行)` | 7488.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L502) |
| <a id="row-503-62023"></a> `(见原行)` | 6200.07 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L503) |
| <a id="row-504-62023"></a> `(见原行)` | 6759.62 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L504) |
| <a id="row-505-62023"></a> `(见原行)` | 6231.45 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L505) |
| <a id="row-506-62023"></a> `(见原行)` | 5184.91 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L506) |

### M=16384, N=4096, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-510-62023"></a> `(见原行)` | 18673.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L510) |
| <a id="row-511-62023"></a> `(见原行)` | 16588.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L511) |
| <a id="row-512-62023"></a> `(见原行)` | 16446.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L512) |
| <a id="row-513-62023"></a> `(见原行)` | 14572.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L513) |
| <a id="row-516-62023"></a> `(见原行)` | 15476.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L516) |
| <a id="row-517-62023"></a> `(见原行)` | 12472.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L517) |
| <a id="row-518-62023"></a> `(见原行)` | 13441.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L518) |
| <a id="row-519-62023"></a> `(见原行)` | 12392.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L519) |
| <a id="row-520-62023"></a> `(见原行)` | 14962.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L520) |
| <a id="row-521-62023"></a> `(见原行)` | 12402.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L521) |
| <a id="row-522-62023"></a> `(见原行)` | 13478 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L522) |
| <a id="row-523-62023"></a> `(见原行)` | 12439.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L523) |
| <a id="row-524-62023"></a> `(见原行)` | 10854.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L524) |

### M=16384, N=4096, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-528-62023"></a> `(见原行)` | 38720.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L528) |
| <a id="row-529-62023"></a> `(见原行)` | 34699.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L529) |
| <a id="row-530-62023"></a> `(见原行)` | 36124 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L530) |
| <a id="row-531-62023"></a> `(见原行)` | 28589 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L531) |
| <a id="row-534-62023"></a> `(见原行)` | 30187 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L534) |
| <a id="row-535-62023"></a> `(见原行)` | 25136.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L535) |
| <a id="row-536-62023"></a> `(见原行)` | 26807.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L536) |
| <a id="row-537-62023"></a> `(见原行)` | 25338.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L537) |
| <a id="row-538-62023"></a> `(见原行)` | 30067.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L538) |
| <a id="row-539-62023"></a> `(见原行)` | 25045.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L539) |
| <a id="row-540-62023"></a> `(见原行)` | 26841.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L540) |
| <a id="row-541-62023"></a> `(见原行)` | 24953.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L541) |
| <a id="row-542-62023"></a> `(见原行)` | 19741.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L542) |

### M=16384, N=8192, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-546-62023"></a> `(见原行)` | 18363.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L546) |
| <a id="row-547-62023"></a> `(见原行)` | 16349.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L547) |
| <a id="row-548-62023"></a> `(见原行)` | 14822.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L548) |
| <a id="row-549-62023"></a> `(见原行)` | 14455.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L549) |
| <a id="row-552-62023"></a> `(见原行)` | 14913.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L552) |
| <a id="row-553-62023"></a> `(见原行)` | 12080.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L553) |
| <a id="row-554-62023"></a> `(见原行)` | 13070.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L554) |
| <a id="row-555-62023"></a> `(见原行)` | 12010.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L555) |
| <a id="row-556-62023"></a> `(见原行)` | 14580.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L556) |
| <a id="row-557-62023"></a> `(见原行)` | 12011.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L557) |
| <a id="row-558-62023"></a> `(见原行)` | 13108.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L558) |
| <a id="row-559-62023"></a> `(见原行)` | 12038.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L559) |
| <a id="row-560-62023"></a> `(见原行)` | 9944.32 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L560) |

### M=16384, N=8192, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-564-62023"></a> `(见原行)` | 39447.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L564) |
| <a id="row-565-62023"></a> `(见原行)` | 35190 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L565) |
| <a id="row-566-62023"></a> `(见原行)` | 36579.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L566) |
| <a id="row-567-62023"></a> `(见原行)` | 27938.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L567) |
| <a id="row-570-62023"></a> `(见原行)` | 29245.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L570) |
| <a id="row-571-62023"></a> `(见原行)` | 24570.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L571) |
| <a id="row-572-62023"></a> `(见原行)` | 26550.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L572) |
| <a id="row-573-62023"></a> `(见原行)` | 24885.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L573) |
| <a id="row-574-62023"></a> `(见原行)` | 29284.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L574) |
| <a id="row-575-62023"></a> `(见原行)` | 23896.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L575) |
| <a id="row-576-62023"></a> `(见原行)` | 26114.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L576) |
| <a id="row-577-62023"></a> `(见原行)` | 23878.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L577) |
| <a id="row-578-62023"></a> `(见原行)` | 19277.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L578) |

### M=16384, N=8192, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-582-62023"></a> `(见原行)` | 79113.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L582) |
| <a id="row-583-62023"></a> `(见原行)` | 70984.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L583) |
| <a id="row-584-62023"></a> `(见原行)` | 71768.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L584) |
| <a id="row-585-62023"></a> `(见原行)` | 55919.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L585) |
| <a id="row-588-62023"></a> `(见原行)` | 58238.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L588) |
| <a id="row-589-62023"></a> `(见原行)` | 49202.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L589) |
| <a id="row-590-62023"></a> `(见原行)` | 53332.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L590) |
| <a id="row-591-62023"></a> `(见原行)` | 49598.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L591) |
| <a id="row-592-62023"></a> `(见原行)` | 58337.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L592) |
| <a id="row-593-62023"></a> `(见原行)` | 47820 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L593) |
| <a id="row-594-62023"></a> `(见原行)` | 51882.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L594) |
| <a id="row-595-62023"></a> `(见原行)` | 47808.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L595) |
| <a id="row-596-62023"></a> `(见原行)` | 38115.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L596) |

### M=16384, N=16384, K=2048

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-600-62023"></a> `(见原行)` | 40081 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L600) |
| <a id="row-601-62023"></a> `(见原行)` | 39662.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L601) |
| <a id="row-602-62023"></a> `(见原行)` | 36465.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L602) |
| <a id="row-603-62023"></a> `(见原行)` | 28340.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L603) |
| <a id="row-606-62023"></a> `(见原行)` | 28734 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L606) |
| <a id="row-607-62023"></a> `(见原行)` | 25330.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L607) |
| <a id="row-608-62023"></a> `(见原行)` | 26691.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L608) |
| <a id="row-609-62023"></a> `(见原行)` | 25412.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L609) |
| <a id="row-610-62023"></a> `(见原行)` | 28796 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L610) |
| <a id="row-611-62023"></a> `(见原行)` | 23398.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L611) |
| <a id="row-612-62023"></a> `(见原行)` | 25562.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L612) |
| <a id="row-613-62023"></a> `(见原行)` | 23460.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L613) |
| <a id="row-614-62023"></a> `(见原行)` | 19401.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L614) |

### M=16384, N=16384, K=4096

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-618-62023"></a> `(见原行)` | 81405.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L618) |
| <a id="row-619-62023"></a> `(见原行)` | 75394.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L619) |
| <a id="row-620-62023"></a> `(见原行)` | 75672.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L620) |
| <a id="row-621-62023"></a> `(见原行)` | 55545.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L621) |
| <a id="row-624-62023"></a> `(见原行)` | 57644.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L624) |
| <a id="row-625-62023"></a> `(见原行)` | 50404.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L625) |
| <a id="row-626-62023"></a> `(见原行)` | 53506.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L626) |
| <a id="row-627-62023"></a> `(见原行)` | 50226.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L627) |
| <a id="row-628-62023"></a> `(见原行)` | 57276.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L628) |
| <a id="row-629-62023"></a> `(见原行)` | 46614.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L629) |
| <a id="row-630-62023"></a> `(见原行)` | 50918.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L630) |
| <a id="row-631-62023"></a> `(见原行)` | 46730.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L631) |
| <a id="row-632-62023"></a> `(见原行)` | 38292.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L632) |

### M=16384, N=16384, K=8192

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-636-62023"></a> `(见原行)` | 162888 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L636) |
| <a id="row-637-62023"></a> `(见原行)` | 151185 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L637) |
| <a id="row-638-62023"></a> `(见原行)` | 151302 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L638) |
| <a id="row-639-62023"></a> `(见原行)` | 112418 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L639) |
| <a id="row-642-62023"></a> `(见原行)` | 115733 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L642) |
| <a id="row-643-62023"></a> `(见原行)` | 100364 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L643) |
| <a id="row-644-62023"></a> `(见原行)` | 106371 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L644) |
| <a id="row-645-62023"></a> `(见原行)` | 102497 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L645) |
| <a id="row-646-62023"></a> `(见原行)` | 114231 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L646) |
| <a id="row-647-62023"></a> `(见原行)` | 93911.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L647) |
| <a id="row-648-62023"></a> `(见原行)` | 101539 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L648) |
| <a id="row-649-62023"></a> `(见原行)` | 93696.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L649) |
| <a id="row-650-62023"></a> `(见原行)` | 75968.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/sgemm/README.md#L650) |

[返回sgemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
