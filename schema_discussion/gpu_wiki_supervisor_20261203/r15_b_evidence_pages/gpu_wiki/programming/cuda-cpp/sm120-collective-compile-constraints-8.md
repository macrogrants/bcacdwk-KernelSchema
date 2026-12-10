# SM120 collective · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm120_mma_tma_blockwise_scaling · `CollectiveMma`

<a id="gate-bc1e8ce18d0b4bab"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L151)

<a id="gate-b878ee03a8b2d2ed"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@b46b16d0 第 151 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L151)

<a id="gate-fbcda7672a724703"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L155)

<a id="gate-cb26b482d024f422"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 155 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L155)

<a id="gate-0bd147fe868c8ba4"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L155)

<a id="gate-f412ffde700724da"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@b46b16d0 第 155 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L155)

<a id="gate-1a8cac3cf54a6a95"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L185)

<a id="gate-8f5e94b90440ad5f"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 185 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L185)

<a id="gate-c02888cf28dc6ec6"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 185 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L185)

<a id="gate-a4989c662b4cd1dd"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@b46b16d0 第 185 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L185)

<a id="gate-b3efc5b97ad567e9"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L189)

<a id="gate-0e12e7162d884ccc"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 189 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L189)

<a id="gate-249b8dd74fb201cb"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L189)

<a id="gate-dce8dcc3e7243507"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 189 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L189)

<a id="gate-9be7e5da35748c48"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L191)

<a id="gate-cd82b87f9e2df535"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 191 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L191)

<a id="gate-c52dfb3539c795f3"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L191)

<a id="gate-974ef34262fcf1c1"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@b46b16d0 第 191 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L191)

<a id="gate-3d8f0b9581bd89b9"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L157)

<a id="gate-180150ad220b2548"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L157)

<a id="gate-bfb9863f47153fde"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L157)

<a id="gate-5569eec4a3b45a92"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@b46b16d0 第 157 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L157)

<a id="gate-0c583aefb8461b5e"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L159)

<a id="gate-cb8a20187687b7ce"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L159)

<a id="gate-acd00918f07b807d"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L159)

<a id="gate-e0c0f2c057fea1d9"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@b46b16d0 第 159 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L159)

<a id="gate-09f80b1561b2dd6c"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L149)

<a id="gate-460ce471cdb51225"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 149 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L149)

<a id="gate-7d40882b6b24d884"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L149)

<a id="gate-9f876a3a39d53c1c"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@b46b16d0 第 149 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L149)

<a id="gate-f3b16c9ccfa72c32"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L153)

<a id="gate-b47a207e4906469d"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 153 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L153)

<a id="gate-e3ec2c5fc06897b4"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L153)

<a id="gate-2af26e1a56a9de6f"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@b46b16d0 第 153 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L153)

<a id="gate-d8375b3ee30f437d"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L182)

<a id="gate-eea7cdf8b0a5c87d"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 182 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L182)

<a id="gate-7d1e8b3bd4e06a78"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L182)

<a id="gate-a5234898ad4fc024"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 182 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L182)

<a id="gate-adb0c465a1bb1837"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L183)

<a id="gate-fca75a69aed7444f"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 183 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L183)

<a id="gate-ec1741f0077594a2"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L183)

<a id="gate-1d744040fd26a2b6"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 183 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L183)

<a id="gate-1eba99f50be3cb52"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L134)

<a id="gate-1bf91e576c687ecd"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [hpc-ops@383b07ad 第 134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L134)

<a id="gate-27eaefc6bd3e62ad"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L134)

<a id="gate-d06dbd33e75fb129"></a> `size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除。 [cutlass@b46b16d0 第 134 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L134)

<a id="gate-2716daa466d5bb7d"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L133)

<a id="gate-3761e63463e60d05"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [hpc-ops@383b07ad 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L133)

<a id="gate-83df61ba4ba9fea2"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L133)

<a id="gate-cd4bd5c259646667"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [cutlass@b46b16d0 第 133 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L133)

<a id="gate-3aef6701e983e7fc"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L135)

<a id="gate-c4c270340a9f62b0"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [hpc-ops@383b07ad 第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L135)

<a id="gate-6bd399853fb97cf4"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [cutlass@f3fde583 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L135)

<a id="gate-9d81d58589ea22bb"></a> `size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除。 [cutlass@b46b16d0 第 135 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L135)

<a id="gate-3a25cc45b4c37239"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L136)

<a id="gate-b0595681847b9f8b"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [hpc-ops@383b07ad 第 136 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L136)

<a id="gate-674340a80abae02b"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L136)

<a id="gate-c9067b6c4f7a9131"></a> `size<2>(TileShape{})` 必须等于 `ScaleGranularityK`。 [cutlass@b46b16d0 第 136 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L136)

## sm120_sparse_mma_builder · `CollectiveBuilder`

<a id="gate-b9ac93da628d7595"></a> `UseF8f6f4` 必须为真。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L194)

<a id="gate-a610e1fb684b825f"></a> `UseF8f6f4` 必须为真。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L194)

<a id="gate-dffa034225ffc1cb"></a> `GmemLayoutATag`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L165)

<a id="gate-063fa979de492a60"></a> `GmemLayoutATag`、`cutlass::layout::RowMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L165)

<a id="gate-bd02ebfd64e606bc"></a> `GmemLayoutBTag`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L166)

<a id="gate-9671c6f0d95ec1d7"></a> `GmemLayoutBTag`、`cutlass::layout::ColumnMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L166)

<a id="gate-afa720269d029b54"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L162)

<a id="gate-625484269261637c"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L162)

<a id="gate-12f84bd4e8d05faa"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L161)

<a id="gate-def87cb9f0cdc2ad"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L161)

<a id="gate-19b20da0eababbef"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L163)

<a id="gate-a2e34bf09a5bee52"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L163)

## sm120_sparse_mma_tma · `::mma`

<a id="gate-900e4228e54904ee"></a> `Int<DispatchPolicy::StagesA>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 789 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L789)

<a id="gate-50ba5b9332a51057"></a> `Int<DispatchPolicy::StagesA>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 789 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L789)

<a id="gate-f941bd2bb3e26f3d"></a> `Int<DispatchPolicy::StagesA>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@147f5673 第 789 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L789)

<a id="gate-fcdc0aecc3e69308"></a> 当 `条件分支 (UseSmemE)` 生效时，`Int<DispatchPolicy::StagesA>{}` 必须等于 `sE 的 mode 2 长度`。 [cutlass@e8ecfad7 第 792 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L792)

<a id="gate-b9e844223d19b6cc"></a> 当 `条件分支 (UseSmemE)` 生效时，`Int<DispatchPolicy::StagesA>{}` 必须等于 `sE 的 mode 2 长度`。 [cutlass@f3fde583 第 792 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L792)

<a id="gate-70a82a9443db99da"></a> 当 `条件分支 (UseSmemE)` 生效时，`Int<DispatchPolicy::StagesA>{}` 必须等于 `sE 的 mode 2 长度`。 [cutlass@147f5673 第 792 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L792)

<a id="gate-45943cd4cfe4cbfc"></a> `Int<DispatchPolicy::StagesB>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 790 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L790)

<a id="gate-c6a53a8302a10e29"></a> `Int<DispatchPolicy::StagesB>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 790 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L790)

<a id="gate-fac3cccf039304ae"></a> `Int<DispatchPolicy::StagesB>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@147f5673 第 790 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L790)

<a id="gate-21bc80134b10e2ae"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 737 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L737)

<a id="gate-bacf4929633ace9c"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 737 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L737)

<a id="gate-0820a85fa92ef1fa"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@147f5673 第 737 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L737)

<a id="gate-17cd14437ac1c333"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 784 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L784)

<a id="gate-0f273f6907fbe532"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 784 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L784)

<a id="gate-2296978bb20e198a"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@147f5673 第 784 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L784)

<a id="gate-f6d78f448b0e1dc8"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 785 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L785)

<a id="gate-81e3a7c6fb1bd79b"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 785 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L785)

<a id="gate-c453c182ee4bb395"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@147f5673 第 785 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L785)

<a id="gate-1d834da2379bd441"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 781 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L781)

<a id="gate-92f2e8be46acab40"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 781 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L781)

<a id="gate-2b9c7ec19900bf41"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@147f5673 第 781 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L781)

<a id="gate-83a6c7eb3ecd6b3d"></a> `tCsE 的 mode 1 长度` 必须等于 `tCrE_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 783 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L783)

<a id="gate-68247c180bd90623"></a> `tCsE 的 mode 1 长度` 必须等于 `tCrE_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 783 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L783)

<a id="gate-48810076bb577c7b"></a> `tCsE 的 mode 1 长度` 必须等于 `tCrE_copy_view 的 mode 1 长度`。 [cutlass@147f5673 第 783 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L783)

<a id="gate-7ed38fdea8617bcf"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 782 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L782)

<a id="gate-5fe4d55be73ab21e"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 782 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L782)

<a id="gate-47160694da7ff111"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@147f5673 第 782 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L782)

<a id="gate-24940836d923f61b"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度 * Int<AsymmetricKRatio>{}`。 [cutlass@e8ecfad7 第 786 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L786)

<a id="gate-228542519311e953"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度 * Int<AsymmetricKRatio>{}`。 [cutlass@f3fde583 第 786 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L786)

<a id="gate-fdce4f1ecb26be14"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度 * Int<AsymmetricKRatio>{}`。 [cutlass@147f5673 第 786 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L786)

<a id="gate-3b87d1094730e9d2"></a> `A 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@e8ecfad7 第 787 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L787)

<a id="gate-017b3ab322fe3376"></a> `A 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@f3fde583 第 787 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L787)

<a id="gate-37645296992fdc2a"></a> `A 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesA>{}`。 [cutlass@147f5673 第 787 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L787)

<a id="gate-5272b49e304c21c0"></a> `B 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@e8ecfad7 第 788 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L788)

<a id="gate-b3622930802e53bc"></a> `B 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@f3fde583 第 788 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L788)

<a id="gate-35ad0e8d3a2e3b31"></a> `B 的消费分片的 mode 3 长度` 必须等于 `Int<DispatchPolicy::StagesB>{}`。 [cutlass@147f5673 第 788 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L788)

## sm120_sparse_mma_tma · `::thrfrg_E`

<a id="gate-e3ea3fb108f4dbb2"></a> `tensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L397)

<a id="gate-7cd63d985d23a754"></a> `tensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L397)

<a id="gate-b7d3044b1e354a6f"></a> `tensor 的秩` 最小为 `Int<2>{}`。 [cutlass@147f5673 第 397 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L397)

## sm120_sparse_mma_tma · `CollectiveMma`

<a id="gate-bf8693c00af5119f"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L155)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
