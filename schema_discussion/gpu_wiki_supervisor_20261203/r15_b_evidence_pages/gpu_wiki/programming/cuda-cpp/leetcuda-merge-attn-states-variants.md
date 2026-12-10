# merge-attn-states · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

### 作者本段未单独标明几何

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-60-2181a"></a> `Torch time` | 149.299 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L60) |
| <a id="row-61-ab78d"></a> `Triton time` | 50.995 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L61) |
| <a id="row-62-85e10"></a> `CUDA time` | 15.722 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L62) |
| <a id="row-87-2181a"></a> `Torch time` | 150.216 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L87) |
| <a id="row-88-ab78d"></a> `Triton time` | 51.35 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L88) |
| <a id="row-89-85e10"></a> `CUDA time` | 16.072 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L89) |
| <a id="row-110-2181a"></a> `Torch time` | 322.397 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L110) |
| <a id="row-111-ab78d"></a> `Triton time` | 81.408 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L111) |
| <a id="row-112-85e10"></a> `CUDA time` | 26.824 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/openai-triton/merge-attn-states/README.md#L112) |

[返回merge-attn-states 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
