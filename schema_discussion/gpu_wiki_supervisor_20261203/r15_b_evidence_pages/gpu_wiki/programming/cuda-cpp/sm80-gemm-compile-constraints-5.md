# SM80 gemm · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sgemm_sm80 · `::gemm_device`

<a id="gate-c7e5d9f520a81420"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@df18f5e4 第 61 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L61)

<a id="gate-7abfc4741655c758"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L74)

<a id="gate-fb60f48c042e1112"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L74)

<a id="gate-9bc5e2dd200e55c5"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@df18f5e4 第 64 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L64)

<a id="gate-7d04bdd8d492df7a"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L75)

<a id="gate-db70dc334cd120fa"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L75)

<a id="gate-7f4b394c2ea15335"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@df18f5e4 第 65 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L65)

<a id="gate-27268a73f452c14f"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L81)

<a id="gate-2c3a5e91ab26158f"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L81)

<a id="gate-ed497f7cbcc74ec0"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@df18f5e4 第 71 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L71)

<a id="gate-fad61c0141f50b6e"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L83)

<a id="gate-6ee61299b3c47b5a"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L83)

<a id="gate-cd9bfe74edeb55c4"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@df18f5e4 第 73 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L73)

<a id="gate-b5a59faf9878c441"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L82)

<a id="gate-12057e93cc050782"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L82)

<a id="gate-ca4b74150b58068d"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@df18f5e4 第 72 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L72)

<a id="gate-0ff1e9c65cd36b8f"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L85)

<a id="gate-afa1b1607668cde5"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L85)

<a id="gate-ae86f0d31ad7a73a"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@df18f5e4 第 75 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L75)

<a id="gate-e20a868e7190a43a"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L86)

<a id="gate-1260cb37e478c892"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L86)

<a id="gate-bcafde075588072a"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@df18f5e4 第 76 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L76)

<a id="gate-b5418484da78e0df"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L84)

<a id="gate-c0e38ac30f157116"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L84)

<a id="gate-a62cba86b89aaaa7"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@df18f5e4 第 74 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L74)

<a id="gate-d3402d5284f3aa63"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L126)

<a id="gate-887d378491f3a55c"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L126)

<a id="gate-40425a640e86c6eb"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@df18f5e4 第 115 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L115)

<a id="gate-33692d6f633cf2da"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L128)

<a id="gate-6c8a5d4b52351aae"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L128)

<a id="gate-d2e7369b2fd72ab9"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@df18f5e4 第 117 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L117)

<a id="gate-8dbcb8478f9b506c"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L127)

<a id="gate-465acaf673373a8b"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L127)

<a id="gate-be818be937f21ef5"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@df18f5e4 第 116 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L116)

<a id="gate-e329f0d89775b286"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L129)

<a id="gate-29d4f0c83d215fa1"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_sm80.cu#L129)

<a id="gate-32a65c03b78604c4"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@df18f5e4 第 118 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_sm80.cu#L118)

[返回SM80 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a9d89cbcc)
