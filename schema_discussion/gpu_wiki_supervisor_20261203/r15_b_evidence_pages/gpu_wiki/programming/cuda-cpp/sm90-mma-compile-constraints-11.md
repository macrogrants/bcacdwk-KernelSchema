# SM90 mma · 编译时的形状与类型条件（11）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## wgmma_tma_sm90 · `::gemm_device`

<a id="gate-4851c4a8caf50940"></a> `size<0>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@71275920 第 87 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L87)

<a id="gate-cc72859a327f933b"></a> `size<1>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L88)

<a id="gate-129119fd46b27926"></a> `size<1>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@147f5673 第 88 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L88)

<a id="gate-5650a05df9ac89cd"></a> `size<1>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@71275920 第 88 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L88)

<a id="gate-cba682fc00e63b48"></a> `size<1>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L89)

<a id="gate-8430d9af907303d3"></a> `size<1>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@147f5673 第 89 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L89)

<a id="gate-37ac8c5cce14d8fd"></a> `size<1>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L89)

[返回SM90 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
