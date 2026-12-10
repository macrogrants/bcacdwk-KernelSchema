# SM103 collective · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm103_blockscaled_umma_builder · `CollectiveBuilder`

<a id="gate-1aca464b39f0f253"></a> `size<2>(TileShape_MNK{})` 必须等于 `_768{}`。 [cutlass@e8ecfad7 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L368)

<a id="gate-efd210fcd35000c5"></a> `size<2>(TileShape_MNK{})` 必须等于 `_768{}`。 [hpc-ops@383b07ad 第 368 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L368)

<a id="gate-e32d4437a13478fe"></a> `size<2>(TileShape_MNK{})` 必须等于 `_768{}`。 [cutlass@f3fde583 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L365)

<a id="gate-bf5366d09ee5cfe5"></a> `size<2>(TileShape_MNK{})` 必须等于 `_768{}`。 [cutlass@71275920 第 368 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L368)

[返回SM103 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-7b6b79958)
