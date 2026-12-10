# SM120 collective · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm120_blockscaled_mma_tma · `::mma`

<a id="gate-22e4077f8df377f0"></a> `B 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@147f5673 第 786 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L786)

<a id="gate-bb4a55d9fd540f83"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 797 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L797)

<a id="gate-06920ece0cdfa43d"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [hpc-ops@383b07ad 第 771 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L771)

<a id="gate-753f9b41ada1b7c3"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 771 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L771)

<a id="gate-b10403daa94a8ad9"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@147f5673 第 771 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L771)

<a id="gate-248cbe4fac0ae428"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 800 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L800)

<a id="gate-a9fbf6177db67f56"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [hpc-ops@383b07ad 第 774 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L774)

<a id="gate-c2fa23a059d655dd"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 774 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L774)

<a id="gate-38b4de074f4a0c2e"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@147f5673 第 774 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L774)

<a id="gate-40d2dc6ceaf8aa4e"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 806 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L806)

<a id="gate-223929a90720e6a6"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [hpc-ops@383b07ad 第 780 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L780)

<a id="gate-1f77cb5026b343dd"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 780 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L780)

<a id="gate-b4ddd41f2ea16915"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCrSFA_copy_view 的 mode 2 长度`。 [cutlass@147f5673 第 780 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L780)

<a id="gate-b7db90edd5a72683"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [cutlass@e8ecfad7 第 809 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L809)

<a id="gate-f11963a0a7ac1455"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [hpc-ops@383b07ad 第 783 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L783)

<a id="gate-1d30ceded4622201"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [cutlass@f3fde583 第 783 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L783)

<a id="gate-c7c080ecd4ebb3d1"></a> `tCsSFA 的 mode 2 长度` 必须等于 `tCsSFB 的 mode 2 长度`。 [cutlass@147f5673 第 783 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L783)

<a id="gate-bd6f62a2da67f11b"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@e8ecfad7 第 801 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L801)

<a id="gate-fed026b6180eaafc"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [hpc-ops@383b07ad 第 775 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L775)

<a id="gate-7298b73203182a04"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@f3fde583 第 775 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L775)

<a id="gate-be67e4fb2e3fac2e"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@147f5673 第 775 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L775)

<a id="gate-2b276782aa23467a"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [cutlass@e8ecfad7 第 810 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L810)

<a id="gate-6b6acee318748fbd"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [hpc-ops@383b07ad 第 784 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L784)

<a id="gate-cafdb65ea0e62558"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [cutlass@f3fde583 第 784 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L784)

<a id="gate-b4de3cfec65fae18"></a> `tCsSFA 的 mode 3 长度` 必须等于 `tCsSFB 的 mode 3 长度`。 [cutlass@147f5673 第 784 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L784)

## sm120_blockscaled_mma_tma · `::thrfrg_SFA`

<a id="gate-41302c9f71910842"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 435 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L435)

<a id="gate-6d5e8b1191badce5"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [hpc-ops@383b07ad 第 424 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L424)

<a id="gate-f2fc02d74dd43a25"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 424 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L424)

<a id="gate-5b44944fc3621fef"></a> `sfatensor 的秩` 最小为 `Int<2>{}`。 [cutlass@147f5673 第 424 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L424)

## sm120_blockscaled_mma_tma · `::thrfrg_SFB`

<a id="gate-93357862b929ca74"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 470 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L470)

<a id="gate-37d29130f32beee0"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [hpc-ops@383b07ad 第 459 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L459)

<a id="gate-4530432f1a670901"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 459 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L459)

<a id="gate-9c756ca820f8dbc2"></a> `sfbtensor 的秩` 最小为 `Int<2>{}`。 [cutlass@147f5673 第 459 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L459)

## sm120_blockscaled_mma_tma · `CollectiveMma`

<a id="gate-f64c2f96a058da57"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L172)

<a id="gate-9c6d8c422a48aa52"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 172 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L172)

<a id="gate-1b69755542684ffc"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L172)

<a id="gate-85d74385efc1bce9"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 172 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L172)

<a id="gate-f1de1a05aceb4ccb"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L176)

<a id="gate-7eb85c2fa6da28a8"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 176 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L176)

<a id="gate-4408f8605604bd5d"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L176)

<a id="gate-787f4125f878e5ab"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 176 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L176)

<a id="gate-5fe8fdee90f4074c"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L173)

<a id="gate-1f5772ce71b98e4c"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 173 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L173)

<a id="gate-9a5446d33252acb9"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 173 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L173)

<a id="gate-7a7519dc8e52156c"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 173 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L173)

<a id="gate-5962e5af24a49985"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L177)

<a id="gate-1148647020a53c93"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 177 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L177)

<a id="gate-8bdf2a3adf3d182a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L177)

<a id="gate-a9bef6a5116a7279"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 177 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L177)

<a id="gate-6f86efa8e0f1fa1e"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L220)

<a id="gate-88b93c1408d8317c"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 209 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L209)

<a id="gate-eda692bc02082847"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 209 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L209)

<a id="gate-226fc7d6e43cc573"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@147f5673 第 209 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L209)

<a id="gate-8590f57c607bfe35"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L224)

<a id="gate-42c830396c91c809"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 213 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L213)

<a id="gate-3c890d4796f3b5e9"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L213)

<a id="gate-2c7c7f163dcc684c"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@147f5673 第 213 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L213)

<a id="gate-bdb34975d068a456"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L225)

<a id="gate-a47fd20726d7ddfe"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L214)

<a id="gate-a264d7e664c85b2c"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L214)

<a id="gate-9d79f1b6fe0cfb89"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@147f5673 第 214 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L214)

<a id="gate-3ec9e5e657f986e1"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L102)

<a id="gate-baa986c7c9eaee12"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L102)

<a id="gate-7c60d93ec6f670db"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L102)

<a id="gate-828713f48f861441"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@147f5673 第 102 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L102)

<a id="gate-134d57ebbc2b99ea"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L179)

<a id="gate-295b28177ad664ae"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 179 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L179)

<a id="gate-f11a7b589dc9f2d4"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L179)

<a id="gate-723259d98f4a12b5"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@147f5673 第 179 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L179)

<a id="gate-46e46855acea4ad3"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L181)

<a id="gate-1500e933fdc04d19"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 181 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L181)

<a id="gate-05169d8b6a67a1e0"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@f3fde583 第 181 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L181)

<a id="gate-38f1042204da5d02"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@147f5673 第 181 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L181)

<a id="gate-34125171e91a59a6"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L171)

<a id="gate-87ff9d26ef5eb419"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 171 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L171)

<a id="gate-3d10fe09d8e090d1"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L171)

<a id="gate-c005354c07488c89"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@147f5673 第 171 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L171)

<a id="gate-b65ffa416f428b9a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L175)

<a id="gate-dea7077cadaff91d"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 175 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L175)

<a id="gate-adc3918afe778631"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 175 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L175)

<a id="gate-725cb68a3d11d29d"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@147f5673 第 175 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L175)

<a id="gate-da8c1a43af67f5c2"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L217)

<a id="gate-57341dea2e709fba"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 206 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L206)

<a id="gate-d53e1e348de1520e"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L206)

<a id="gate-d2a97bee409b32d1"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@147f5673 第 206 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L206)

<a id="gate-8f9da71764a719dd"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L218)

<a id="gate-1e36327415ef0709"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 207 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L207)

<a id="gate-bc9278df9b793a19"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L207)

<a id="gate-b4925df961191693"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@147f5673 第 207 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L207)

## sm120_blockscaled_sparse_mma_builder · `CollectiveBuilder`

<a id="gate-a8a7ab332d5979cc"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L177)

<a id="gate-90843952b5670465"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L177)

<a id="gate-23029497614003f9"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@73c59c05 第 177 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L177)

<a id="gate-34fb656085c8184d"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L176)

<a id="gate-beaba7a50b70bcce"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L176)

<a id="gate-ed670303b8e22e39"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@73c59c05 第 176 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L176)

<a id="gate-200a3816862711c0"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L179)

<a id="gate-e6236d83c7e865c8"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L179)

<a id="gate-ab37c815c22ed1f9"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@73c59c05 第 179 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L179)

## sm120_blockscaled_sparse_mma_tma · `::mma`

<a id="gate-9e26ec602f29001a"></a> `Int<DispatchPolicy::StagesA>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 1092 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1092)

<a id="gate-a72c6d23a19dee2c"></a> `Int<DispatchPolicy::StagesA>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 1091 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1091)

<a id="gate-00d1ed84d20fd7a2"></a> `Int<DispatchPolicy::StagesA>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@147f5673 第 1092 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1092)

<a id="gate-697f86f89cbe79ce"></a> `Int<DispatchPolicy::StagesA>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@71275920 第 1092 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1092)

<a id="gate-383ebcac34190210"></a> 当 `条件分支 (UseSmemE)` 生效时，`Int<DispatchPolicy::StagesA>{}` 必须等于 `sE 的 mode 2 长度`。 [cutlass@e8ecfad7 第 1106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1106)

<a id="gate-68c8f4dc551ad708"></a> 当 `条件分支 (UseSmemE)` 生效时，`Int<DispatchPolicy::StagesA>{}` 必须等于 `sE 的 mode 2 长度`。 [cutlass@f3fde583 第 1105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1105)

<a id="gate-422024b7781a58f6"></a> 当 `条件分支 (UseSmemE)` 生效时，`Int<DispatchPolicy::StagesA>{}` 必须等于 `sE 的 mode 2 长度`。 [cutlass@147f5673 第 1106 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1106)

<a id="gate-17deea34571c11e8"></a> 当 `条件分支 (UseSmemE)` 生效时，`Int<DispatchPolicy::StagesA>{}` 必须等于 `sE 的 mode 2 长度`。 [cutlass@71275920 第 1106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1106)

<a id="gate-6e953a347fcd3eaa"></a> `Int<DispatchPolicy::StagesB>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 1093 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1093)

<a id="gate-48d26f25d35ca35e"></a> `Int<DispatchPolicy::StagesB>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 1092 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1092)

<a id="gate-206a037528488d5a"></a> `Int<DispatchPolicy::StagesB>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@147f5673 第 1093 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1093)

<a id="gate-eaa49caa53bca18e"></a> `Int<DispatchPolicy::StagesB>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@71275920 第 1093 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1093)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
