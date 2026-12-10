# SM90 gemm · 编译时的形状与类型条件（14）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## wgmma_sm90 · `::gemm_device`

<a id="gate-a70326a4e4e74035"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@f3fde583 第 169 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L169)

<a id="gate-6abaa36cec47d33a"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L170)

<a id="gate-d9826c9e3b63afeb"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L89)

<a id="gate-45e247b4862d9f10"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@df18f5e4 第 91 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L91)

<a id="gate-f350bdbc36ad4e6d"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L87)

<a id="gate-c1d7112f3868a08c"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L88)

<a id="gate-462dbd26825059ca"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L79)

<a id="gate-a148a43fae227b62"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L80)

<a id="gate-ca173abdd471e354"></a> `SmemLayoutA` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 83 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L83)

<a id="gate-85a17efe1d4dbb02"></a> `SmemLayoutB` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 84 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L84)

<a id="gate-d9ff62d441283f8b"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L74)

<a id="gate-fe71b99261c36681"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@df18f5e4 第 81 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L81)

<a id="gate-e9a710f578a19b4a"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L73)

<a id="gate-16b728bc8aa1b836"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L80)

<a id="gate-4ba7c1d067a70ca0"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L76)

<a id="gate-0b03ae716cf4b20b"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L77)

<a id="gate-f96c6ba1a8191d1d"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L82)

<a id="gate-cd2c3236df0bc1b6"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L83)

<a id="gate-a6567a5c17342810"></a> `size<0>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@df18f5e4 第 86 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L86)

<a id="gate-9069418446b3472e"></a> `size<0>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@df18f5e4 第 87 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L87)

<a id="gate-57a87584faa8bf72"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L84)

<a id="gate-43b2bdc647ed281a"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L85)

<a id="gate-c86a0b4d57598d44"></a> `size<1>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@df18f5e4 第 88 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L88)

<a id="gate-26da93c526bfd3a0"></a> `size<1>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@df18f5e4 第 89 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/wgmma_sm90.cu#L89)

<a id="gate-199e42df0fa26356"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L127)

<a id="gate-b3feec733b8c6dee"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L129)

<a id="gate-845f242ea9973bd0"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L128)

<a id="gate-9d628736ebd4c64c"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L130)

## wgmma_tma_sm90 · `::gemm_device`

<a id="gate-bd14e47e38c22fc5"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L91)

<a id="gate-431108a848055535"></a> `SmemLayoutA` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L83)

<a id="gate-1c9401e51c219be4"></a> `SmemLayoutB` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L84)

<a id="gate-e67c1dd33d059ea6"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L81)

<a id="gate-91a7093475c6830d"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L80)

<a id="gate-6071242f23e9c24c"></a> `size<0>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L86)

<a id="gate-a2a7bc9134ebb96f"></a> `size<0>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L87)

<a id="gate-62c88ff31928acbe"></a> `size<1>(SmemLayoutA{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L88)

<a id="gate-9adff297b969942b"></a> `size<1>(SmemLayoutB{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_tma_sm90.cu#L89)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
