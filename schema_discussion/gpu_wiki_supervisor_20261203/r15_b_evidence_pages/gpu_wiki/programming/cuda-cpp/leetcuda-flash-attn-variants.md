# flash-attn · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

### B=1, H=8, N=8192, D=64, Warmup: 1, Iters: 10

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-142-62023"></a> `(见原行)` | 20999.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L142) |
| <a id="row-143-62023"></a> `(见原行)` | 5120.73 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L143) |
| <a id="row-144-62023"></a> `(见原行)` | 5004.29 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L144) |
| <a id="row-145-62023"></a> `(见原行)` | 3462.29 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L145) |
| <a id="row-146-62023"></a> `(见原行)` | 3658.91 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L146) |
| <a id="row-147-62023"></a> `(见原行)` | 2551.7 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L147) |
| <a id="row-148-62023"></a> `(见原行)` | 2532.17 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L148) |
| <a id="row-149-62023"></a> `(见原行)` | 2776.57 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L149) |
| <a id="row-150-62023"></a> `(见原行)` | 2596.93 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L150) |
| <a id="row-151-62023"></a> `(见原行)` | 3776.55 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L151) |

### B=1, H=48, N=8192, D=64, Warmup: 1, Iters: 10

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-159-62023"></a> `(见原行)` | 1.70871e+06 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L159) |
| <a id="row-160-62023"></a> `(见原行)` | 32308.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L160) |
| <a id="row-161-62023"></a> `(见原行)` | 31260.3 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L161) |
| <a id="row-162-62023"></a> `(见原行)` | 23505.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L162) |
| <a id="row-163-62023"></a> `(见原行)` | 24225.8 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L163) |
| <a id="row-164-62023"></a> `(见原行)` | 17338.2 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L164) |
| <a id="row-165-62023"></a> `(见原行)` | 17652.5 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L165) |
| <a id="row-166-62023"></a> `(见原行)` | 18073.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L166) |
| <a id="row-167-62023"></a> `(见原行)` | 17378.9 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L167) |
| <a id="row-168-62023"></a> `(见原行)` | 22468.1 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L168) |

### B=1, H=8, N=8192, D=512, Warmup: 1, Iters: 10

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-175-62023"></a> `(见原行)` | 48775.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L175) |
| <a id="row-176-62023"></a> `(见原行)` | 47503.4 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L176) |
| <a id="row-177-62023"></a> `(见原行)` | 66486.6 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L177) |

### B=1, H=48, N=16384, D=512, Warmup: 1, Iters: 10

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-184-62023"></a> `(见原行)` | 374544 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L184) |
| <a id="row-185-62023"></a> `(见原行)` | 320543 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L185) |
| <a id="row-186-62023"></a> `(见原行)` | 370043 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L186) |
| <a id="row-187-62023"></a> `(见原行)` | 318720 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L187) |
| <a id="row-188-62023"></a> `(见原行)` | 374688 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L188) |
| <a id="row-189-62023"></a> `(见原行)` | 321804 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L189) |
| <a id="row-190-62023"></a> `(见原行)` | 383508 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L190) |
| <a id="row-191-62023"></a> `(见原行)` | 290311 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L191) |
| <a id="row-192-62023"></a> `(见原行)` | 452075 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L192) |

[返回flash-attn 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
