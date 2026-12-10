# PORTABLE gemm · 编译时的形状与类型条件（24）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sgemm_1 · `::gemm_device`

<a id="gate-dab3af619e360729"></a> `cta_tiler 的 mode 2 长度 % tA 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L72)

<a id="gate-68a8c9b60fc4a857"></a> `cta_tiler 的 mode 2 长度 % tA 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L72)

<a id="gate-b85b804bad983d73"></a> `cta_tiler 的 mode 2 长度 % tA 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 72 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L72)

<a id="gate-6c51bb4824000568"></a> `cta_tiler 的 mode 2 长度 % tB 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_1.cu#L74)

<a id="gate-ba2e4ede7ae40c09"></a> `cta_tiler 的 mode 2 长度 % tB 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_1.cu#L74)

<a id="gate-cb91c9279feecfff"></a> `cta_tiler 的 mode 2 长度 % tB 的 mode 1 长度` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 74 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/cute/tutorial/sgemm_1.cu#L74)

## sgemm_2 · `::gemm_device`

<a id="gate-35a7a6ac51c06d5d"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L80)

<a id="gate-bdcfe43e252bb66f"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L80)

<a id="gate-d63dfca69d25b0bc"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,1>(shape_MNK), dC`。 [cutlass@147f5673 第 80 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L80)

<a id="gate-71f3538dd6fb1aaa"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L78)

<a id="gate-a8e4961cf9668cb0"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L78)

<a id="gate-39695bcb93fca4f9"></a> 两个 mode 的嵌套结构必须相容，传入 `select<0,2>(shape_MNK), dA`。 [cutlass@147f5673 第 78 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L78)

<a id="gate-702d3a1e25a7371a"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L79)

<a id="gate-ee4c580c2ff5302d"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L79)

<a id="gate-a9800bf7239b3a4a"></a> 两个 mode 的嵌套结构必须相容，传入 `select<1,2>(shape_MNK), dB`。 [cutlass@147f5673 第 79 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L79)

<a id="gate-31e22a2246936c2e"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L67)

<a id="gate-e6bc9bd27a13cba1"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L67)

<a id="gate-3bc02f085da03c80"></a> `ASmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 67 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L67)

<a id="gate-a4f154dfa2b8b0eb"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L68)

<a id="gate-22276f125636197b"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L68)

<a id="gate-75a42355c9d06d7f"></a> `BSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 68 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L68)

<a id="gate-0820442822fff7fb"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L69)

<a id="gate-619fac8b1d378d3a"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L69)

<a id="gate-566c1c95e782edb7"></a> `CSmemLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 69 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L69)

<a id="gate-229a76e7cb45673e"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L62)

<a id="gate-33fa433b4dbf6a9f"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L62)

<a id="gate-7fcad87308e98711"></a> `cta_tiler 的秩` 必须等于 `Int<3>{}`。 [cutlass@147f5673 第 62 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L62)

<a id="gate-8bd26903f138b42a"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L61)

<a id="gate-cdf4ec8c585fdb82"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L61)

<a id="gate-51511f28ef510ced"></a> `shape_MNK 的秩` 必须等于 `Int<3>{}`。 [cutlass@147f5673 第 61 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L61)

<a id="gate-603f27a428b00259"></a> `shape(tCrC)` 必须等于 `shape(tCgC)`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L147)

<a id="gate-00b5a03015f7f68c"></a> `shape(tCrC)` 必须等于 `shape(tCgC)`。 [cutlass@f3fde583 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L147)

<a id="gate-7716a63d2508b2f0"></a> `shape(tCrC)` 必须等于 `shape(tCgC)`。 [cutlass@147f5673 第 147 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L147)

<a id="gate-9b00562d82b9a27b"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L64)

<a id="gate-a8ca8063d04ddb49"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L64)

<a id="gate-36ccf3ed8a5195d9"></a> `size(copy_a)` 必须等于 `size(mma)`。 [cutlass@147f5673 第 64 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L64)

<a id="gate-a5a5381edc0728cf"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@e8ecfad7 第 65 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L65)

<a id="gate-85875e0b9efd9965"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@f3fde583 第 65 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L65)

<a id="gate-6a17eba8dd678d57"></a> `size(copy_b)` 必须等于 `size(mma)`。 [cutlass@147f5673 第 65 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L65)

<a id="gate-3fec74a8a06384d6"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L71)

<a id="gate-86cf88e4b1a347b9"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L71)

<a id="gate-86611cfdb4a51294"></a> `size<0>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@147f5673 第 71 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L71)

<a id="gate-dffbb93c801c2a6e"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L73)

<a id="gate-07990ff97b34c4ef"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L73)

<a id="gate-256c130e8a0470de"></a> `size<0>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@147f5673 第 73 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L73)

<a id="gate-755c7e32a90ea12d"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L72)

<a id="gate-54efdf3a1631fd63"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L72)

<a id="gate-d4ee829cc9bdc9cc"></a> `size<0>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 0 长度`。 [cutlass@147f5673 第 72 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L72)

<a id="gate-2834e3dfa4732349"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L75)

<a id="gate-8278d0d743f99fba"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L75)

<a id="gate-e33042240fa7f2fc"></a> `size<1>(ASmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@147f5673 第 75 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L75)

<a id="gate-4f5a8aacef876d5b"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L76)

<a id="gate-f47f5bd8157de889"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L76)

<a id="gate-9e2d4c5c6c2139f4"></a> `size<1>(BSmemLayout{})` 必须等于 `cta_tiler 的 mode 2 长度`。 [cutlass@147f5673 第 76 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L76)

<a id="gate-0bd690c6dffc5247"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L74)

<a id="gate-15f84580551b2dc9"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L74)

<a id="gate-e2928dbdd62b8ef2"></a> `size<1>(CSmemLayout{})` 必须等于 `cta_tiler 的 mode 1 长度`。 [cutlass@147f5673 第 74 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L74)

<a id="gate-da29893cef0d27f3"></a> `tAgA 的 mode 1 长度` 必须等于 `tArA 的 mode 1 长度`。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L122)

<a id="gate-6a6f3f7b274f546a"></a> `tAgA 的 mode 1 长度` 必须等于 `tArA 的 mode 1 长度`。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L122)

<a id="gate-5c752816becc1e38"></a> `tAgA 的 mode 1 长度` 必须等于 `tArA 的 mode 1 长度`。 [cutlass@147f5673 第 122 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L122)

<a id="gate-ad781ff01f1ce81f"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L121)

<a id="gate-28cce01d87da3165"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L121)

<a id="gate-f877bbd1251f79ec"></a> `tAgA 的 mode 1 长度` 必须等于 `tAsA 的 mode 1 长度`。 [cutlass@147f5673 第 121 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L121)

<a id="gate-b796ebe8d08dcb57"></a> `tBgB 的 mode 1 长度` 必须等于 `tBrB 的 mode 1 长度`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L126)

<a id="gate-d1608a83f2f4a73f"></a> `tBgB 的 mode 1 长度` 必须等于 `tBrB 的 mode 1 长度`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L126)

<a id="gate-266e182548e472ff"></a> `tBgB 的 mode 1 长度` 必须等于 `tBrB 的 mode 1 长度`。 [cutlass@147f5673 第 126 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L126)

<a id="gate-e6b489992645cb78"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L125)

<a id="gate-04ade2049ee4f080"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L125)

<a id="gate-5f22527027252e4b"></a> `tBgB 的 mode 1 长度` 必须等于 `tBsB 的 mode 1 长度`。 [cutlass@147f5673 第 125 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L125)

<a id="gate-7743d56806c65639"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L148)

<a id="gate-40263409ecca2fbd"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@f3fde583 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L148)

<a id="gate-0b8f32e91de88e30"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@147f5673 第 148 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L148)

<a id="gate-b87f47918caae4b0"></a> `tAgA 的 mode 2 长度` 必须等于 `tArA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L124)

<a id="gate-88a9dbb60f43a366"></a> `tAgA 的 mode 2 长度` 必须等于 `tArA 的 mode 2 长度`。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L124)

<a id="gate-94f1cc7964aac14e"></a> `tAgA 的 mode 2 长度` 必须等于 `tArA 的 mode 2 长度`。 [cutlass@147f5673 第 124 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L124)

<a id="gate-765d6cfd768ca737"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L123)

<a id="gate-9e5aa2baf06a8fcf"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@f3fde583 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L123)

<a id="gate-5f1719503e0bd84b"></a> `tAgA 的 mode 2 长度` 必须等于 `tAsA 的 mode 2 长度`。 [cutlass@147f5673 第 123 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L123)

<a id="gate-b782cdfb550c6b15"></a> `tBgB 的 mode 2 长度` 必须等于 `tBrB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L128)

<a id="gate-95c81d9e62e4220e"></a> `tBgB 的 mode 2 长度` 必须等于 `tBrB 的 mode 2 长度`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L128)

<a id="gate-477a029f18d31d6b"></a> `tBgB 的 mode 2 长度` 必须等于 `tBrB 的 mode 2 长度`。 [cutlass@147f5673 第 128 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L128)

<a id="gate-c3d0cd187ab5052a"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L127)

<a id="gate-d05698b04f64ae2b"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L127)

<a id="gate-0400b8014d32b461"></a> `tBgB 的 mode 2 长度` 必须等于 `tBsB 的 mode 2 长度`。 [cutlass@147f5673 第 127 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L127)

<a id="gate-b3966988c081942f"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L149)

<a id="gate-505dbaa314368fd2"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L149)

<a id="gate-0ab906ac894e55f3"></a> `tCgC 的 mode 2 长度` 必须等于 `B 的消费分片的 mode 1 长度`。 [cutlass@147f5673 第 149 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L149)

<a id="gate-fa781cd521e56281"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L150)

<a id="gate-2b3ca5729450f969"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/sgemm_2.cu#L150)

<a id="gate-959d087eb2d2a9d1"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@147f5673 第 150 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/cute/tutorial/sgemm_2.cu#L150)

## sparse_gemm_compressor · `StructuredSparseCompressorSelector`

<a id="gate-8c4a92dfbd36fb8d"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L246)

<a id="gate-b0e8ad3f078079ef"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L246)

<a id="gate-af0c6b3013c7b00b"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sparse_gemm_compressor.hpp#L245)

## sparse_gemm_operation_3x · `SparseGemmUniversal3xOperation`

<a id="gate-460d57c1a88b1829"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L93)

<a id="gate-90a03fc2bbf4689d"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/sparse_gemm_operation_3x.hpp#L93)

## static_tile_scheduler · `StaticPersistentTileScheduler::to_underlying_arguments`

<a id="gate-314f5187f4038637"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L111)

<a id="gate-ce1de10df81fbb92"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 111 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L111)

<a id="gate-1d32de3a5578dbf5"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L111)

<a id="gate-34254aaa34b9c7f9"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 111 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L111)

<a id="gate-e7232c4e82ba3e37"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L110)

<a id="gate-b80c7dbde5156317"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 110 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L110)

<a id="gate-4b430ddbd18972d9"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L110)

<a id="gate-b5e00e5f33010e77"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 110 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/static_tile_scheduler.hpp#L110)

## stride · `::compact_major`

<a id="gate-579f37fe7f371057"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`Shape` 必须满足元组类型条件。 [cute-gemm@37f3a01e 第 344 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L344)

<a id="gate-df9e68c62199e7d5"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`Shape` 必须满足元组类型条件。 [cutlass@f3fde583 第 352 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L352)

<a id="gate-2cc814d02c027cdc"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Current>::value`。 [cute-gemm@37f3a01e 第 345 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L345)

<a id="gate-02b577763cd8a84a"></a> 当 `条件分支 (is_tuple<Current>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Current>::value`。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L353)

## stride · `::compact_order`

<a id="gate-ee66e0b7a5545d48"></a> 当 `条件分支 (is_congruent<Shape,Order>::value)，前项的 else 分支` 生效时，`rank(Shape{})` 必须等于 `rank(Order{})`。 [cute-gemm@37f3a01e 第 429 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L429)

<a id="gate-e7b7c29f5139bfb8"></a> 当 `条件分支 (is_tuple<Order>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Order>::value`。 [cutlass@f3fde583 第 416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L416)

## stride · `::crd2crd`

<a id="gate-4933d865ac0f3dea"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<DShape>::value`。 [cute-gemm@37f3a01e 第 254 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L254)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
