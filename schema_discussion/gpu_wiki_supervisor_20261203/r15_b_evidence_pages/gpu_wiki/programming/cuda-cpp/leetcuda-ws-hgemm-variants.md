# ws-hgemm · 原 CUDA 变体与计时边界

按相同 shape 对照标量、向量或 packed 变量，先核输入类型和边界处理。这里的时间来自作者 README，不能把编译命令示例中的架构当成设备回显，亦不能作为单条指令的吞吐。

<a id="row-7-5cd91"></a> `ws_hgemm_naive_cute_kernel` 在锁版实现中有同名源位置；下面的时间标签若未给出符号或相同输入，只按作者单独展示的变体比较。 [对应定义](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L355)

### 作者本段未单独标明几何

| 作者变体标签 | 独立换算的时间 | 原位置 |
|---|---|---|
| <a id="row-20-79936"></a> `out_ws_hgemm_naive_cute` | 3719.75 µs | [作者计时行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/README.md#L20) |

[返回ws-hgemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
