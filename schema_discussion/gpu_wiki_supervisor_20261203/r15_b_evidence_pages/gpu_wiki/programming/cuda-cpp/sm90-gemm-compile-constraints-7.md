# SM90 gemm · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90_gmma_sparse_ext · `GMMA_64x200x32_F32BF16BF16_RS`

<a id="gate-bc0340b4ff9354c2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10807 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10807)

## mma_sm90_gmma_sparse_ext · `GMMA_64x200x32_F32F16F16_RS`

<a id="gate-8680128662fc4ff6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6367 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6367)

## mma_sm90_gmma_sparse_ext · `GMMA_64x208x32_F16F16F16_RS`

<a id="gate-a195aa7cbd6a2014"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2538)

## mma_sm90_gmma_sparse_ext · `GMMA_64x208x32_F32BF16BF16_RS`

<a id="gate-bd12f281bc67a380"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11030 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11030)

## mma_sm90_gmma_sparse_ext · `GMMA_64x208x32_F32F16F16_RS`

<a id="gate-a42096ea96bd1a08"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6590 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6590)

## mma_sm90_gmma_sparse_ext · `GMMA_64x216x32_F16F16F16_RS`

<a id="gate-e428933b6fab23be"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2701 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2701)

## mma_sm90_gmma_sparse_ext · `GMMA_64x216x32_F32BF16BF16_RS`

<a id="gate-aa8fe6b92e35714a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11258 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11258)

## mma_sm90_gmma_sparse_ext · `GMMA_64x216x32_F32F16F16_RS`

<a id="gate-e29a8d5b1a2d1716"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6818 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6818)

## mma_sm90_gmma_sparse_ext · `GMMA_64x224x32_F16F16F16_RS`

<a id="gate-9a8410fda75fbb76"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2866 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2866)

## mma_sm90_gmma_sparse_ext · `GMMA_64x224x32_F32BF16BF16_RS`

<a id="gate-450f39b642ba5507"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11491 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11491)

## mma_sm90_gmma_sparse_ext · `GMMA_64x224x32_F32F16F16_RS`

<a id="gate-60b7305a6a02ce36"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7051 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7051)

## mma_sm90_gmma_sparse_ext · `GMMA_64x232x32_F16F16F16_RS`

<a id="gate-f49bb193a9399dac"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3034 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3034)

## mma_sm90_gmma_sparse_ext · `GMMA_64x232x32_F32BF16BF16_RS`

<a id="gate-8e7ec3ae6e9d95b0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11729 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11729)

## mma_sm90_gmma_sparse_ext · `GMMA_64x232x32_F32F16F16_RS`

<a id="gate-4f72e2c63ec310f6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7289 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7289)

## mma_sm90_gmma_sparse_ext · `GMMA_64x240x32_F16F16F16_RS`

<a id="gate-b5ffd3dfdd83d5ee"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3205)

## mma_sm90_gmma_sparse_ext · `GMMA_64x240x32_F32BF16BF16_RS`

<a id="gate-578a6f998fa3bf23"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11972 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11972)

## mma_sm90_gmma_sparse_ext · `GMMA_64x240x32_F32F16F16_RS`

<a id="gate-b6a96e44843b42ad"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7532 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7532)

## mma_sm90_gmma_sparse_ext · `GMMA_64x248x32_F16F16F16_RS`

<a id="gate-492981074a544bde"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3378 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3378)

## mma_sm90_gmma_sparse_ext · `GMMA_64x248x32_F32BF16BF16_RS`

<a id="gate-6ebb28d50c1ad0dd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 12220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12220)

## mma_sm90_gmma_sparse_ext · `GMMA_64x248x32_F32F16F16_RS`

<a id="gate-51e832bcb51957d1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7780 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7780)

## mma_sm90_gmma_sparse_ext · `GMMA_64x24x32_F16F16F16_RS`

<a id="gate-408e3dfe6ae91225"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L114)

## mma_sm90_gmma_sparse_ext · `GMMA_64x24x32_F32BF16BF16_RS`

<a id="gate-a65331e0966ed091"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7961 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7961)

## mma_sm90_gmma_sparse_ext · `GMMA_64x24x32_F32F16F16_RS`

<a id="gate-402a8726d644e920"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3521 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3521)

## mma_sm90_gmma_sparse_ext · `GMMA_64x40x32_F16F16F16_RS`

<a id="gate-fa8b37d1279f88c7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L222)

## mma_sm90_gmma_sparse_ext · `GMMA_64x40x32_F32BF16BF16_RS`

<a id="gate-109218670b814861"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8077 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8077)

## mma_sm90_gmma_sparse_ext · `GMMA_64x40x32_F32F16F16_RS`

<a id="gate-7f9cfca866007d5c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3637 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3637)

## mma_sm90_gmma_sparse_ext · `GMMA_64x48x32_F16F16F16_RS`

<a id="gate-8a482eebbf656fd0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 333 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L333)

## mma_sm90_gmma_sparse_ext · `GMMA_64x48x32_F32BF16BF16_RS`

<a id="gate-195239962b958ffe"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8200)

## mma_sm90_gmma_sparse_ext · `GMMA_64x48x32_F32F16F16_RS`

<a id="gate-1a281aa7f1d4d0ad"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3760 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3760)

## mma_sm90_gmma_sparse_ext · `GMMA_64x56x32_F16F16F16_RS`

<a id="gate-8863c3a567ad2c1c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 446 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L446)

## mma_sm90_gmma_sparse_ext · `GMMA_64x56x32_F32BF16BF16_RS`

<a id="gate-0e3cf840b2597194"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8328 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8328)

## mma_sm90_gmma_sparse_ext · `GMMA_64x56x32_F32F16F16_RS`

<a id="gate-c29f6cd615d80c8a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3888 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3888)

## mma_sm90_gmma_sparse_ext · `GMMA_64x72x32_F16F16F16_RS`

<a id="gate-3f37c6343bbda7dc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 564 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L564)

## mma_sm90_gmma_sparse_ext · `GMMA_64x72x32_F32BF16BF16_RS`

<a id="gate-4e355f9b4c07df73"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8464 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8464)

## mma_sm90_gmma_sparse_ext · `GMMA_64x72x32_F32F16F16_RS`

<a id="gate-d1e2807afe6f6418"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4024 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4024)

## mma_sm90_gmma_sparse_ext · `GMMA_64x80x32_F16F16F16_RS`

<a id="gate-9a517a93c03f2d02"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 685 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L685)

## mma_sm90_gmma_sparse_ext · `GMMA_64x80x32_F32BF16BF16_RS`

<a id="gate-6774519ae7efddc2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8607 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8607)

## mma_sm90_gmma_sparse_ext · `GMMA_64x80x32_F32F16F16_RS`

<a id="gate-86c91c93251ab9ca"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4167)

## mma_sm90_gmma_sparse_ext · `GMMA_64x88x32_F16F16F16_RS`

<a id="gate-91edb6e2d38e2a90"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 808 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L808)

## mma_sm90_gmma_sparse_ext · `GMMA_64x88x32_F32BF16BF16_RS`

<a id="gate-c51b53ec3a0d96f5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8755 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8755)

## mma_sm90_gmma_sparse_ext · `GMMA_64x88x32_F32F16F16_RS`

<a id="gate-44f29e6bac912a45"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4315 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4315)

## mma_traits_sm90_gmma · `::DescriptorIterator recast_ptr`

<a id="gate-ed5104521b53551c"></a> `NewT`、`uint64_t` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 352 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L352)

<a id="gate-7fe1f83680bb6c2c"></a> `NewT`、`uint64_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 345 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L345)

<a id="gate-39bec5a13c01ec1e"></a> `NewT`、`uint64_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 343 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L343)

## mma_traits_sm90_gmma · `::GmmaDescriptor make_gmma_desc`

<a id="gate-491f9b369616bc5f"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `GMMA::Major::MN`）；（`MajorMode` 必须不同于 `GMMA::Major::K`）。 [cute-gemm@37f3a01e 第 289 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L289)

<a id="gate-891f2ea4aa5bc175"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `Major::MN`）；（`MajorMode` 必须不同于 `Major::K`）。 [cutlass@f3fde583 第 294 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L294)

<a id="gate-58bff42ee9fd4e8c"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `Major::MN`）；（`MajorMode` 必须不同于 `Major::K`）。 [cutlass@df18f5e4 第 296 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L296)

<a id="gate-b4f1c03d586c7794"></a> `TLayout::rank` 必须等于 `2`。 [cute-gemm@37f3a01e 第 197 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L197)

<a id="gate-0ddb9a94bd9e2aa2"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@f3fde583 第 202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L202)

<a id="gate-6dab220e912578e9"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@df18f5e4 第 202 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L202)

<a id="gate-06fa32ac261d4dc3"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@f3fde583 第 245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L245)

<a id="gate-f8f3fba36024f606"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@f3fde583 第 279 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L279)

<a id="gate-b60dc669253b0916"></a> `TEngine` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 196 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L196)

<a id="gate-4f4d5990c9e2054b"></a> `TEngine` 必须满足共享内存条件。 [cutlass@f3fde583 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L201)

<a id="gate-4b7a4bd7f817d1cc"></a> `TEngine` 必须满足共享内存条件。 [cutlass@df18f5e4 第 201 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L201)

<a id="gate-0f82bbddda2d0757"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)` 生效时，`rank<0>(canonical_layout)` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 238 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L238)

<a id="gate-95b6348388335bb7"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)` 生效时，`rank<0>(canonical_layout)` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 273 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L273)

<a id="gate-a97785878cca2364"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`rank<0>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L245)

<a id="gate-4c9ab170dcfaa1a7"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`rank<0>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 280 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L280)

<a id="gate-a1676db91fa35b9f"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)` 生效时，`rank<1>(canonical_layout)` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 239 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L239)

<a id="gate-01837d087be8e2d1"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)` 生效时，`rank<1>(canonical_layout)` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 274 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L274)

<a id="gate-848cefd51547a0de"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`rank<1>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 246 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L246)

<a id="gate-afa496c09fdf6d84"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`rank<1>(canonical_layout)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 281 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L281)

<a id="gate-89c8856bbe0f8b3b"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cute-gemm@37f3a01e 第 264 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L264)

<a id="gate-bdd43124277fc326"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 270 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L270)

<a id="gate-2b5b5a84f4f3b4e3"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 271 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L271)

<a id="gate-021eed06cad657b0"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)` 生效时，`u128_tensor 的 mode 1 长度` 必须等于 `Int<(256 / sizeof_bits<value_type>::value)>{}`。 [cute-gemm@37f3a01e 第 231 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L231)

<a id="gate-33650bc9bb70de28"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(256 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(128 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(512 / sizeof_bits<value_type>::value)>{}`）。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L236)

<a id="gate-2f949078105db114"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(256 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(128 / sizeof_bits<value_type>::value)>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<(512 / sizeof_bits<value_type>::value)>{}`）。 [cutlass@df18f5e4 第 236 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L236)

<a id="gate-5d4896701b24b21f"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)` 生效时，`u128_tensor 的 mode 1 长度` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 266 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L266)

<a id="gate-3f21640a8e255208"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<2>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<4>{}`）。 [cutlass@f3fde583 第 272 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L272)

<a id="gate-2d60dc7607f2dd05"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，以下任选一项：（`u128_tensor 的 mode 1 长度` 必须等于 `Int<2>{}`）；（`u128_tensor 的 mode 1 长度` 必须等于 `Int<4>{}`）。 [cutlass@df18f5e4 第 273 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L273)

<a id="gate-f231c245279252aa"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cute-gemm@37f3a01e 第 243 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L243)

<a id="gate-1fc6e3610034eddd"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cute-gemm@37f3a01e 第 278 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L278)

<a id="gate-94400d90a4f6ba07"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@f3fde583 第 249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L249)

<a id="gate-d3bbf0d985537df0"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@f3fde583 第 283 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L283)

<a id="gate-a58d63c657fe6e39"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@df18f5e4 第 250 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L250)

<a id="gate-2d08db9f6fa4ac59"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@df18f5e4 第 285 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L285)

<a id="gate-c0575f18b9438642"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cute-gemm@37f3a01e 第 246 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L246)

<a id="gate-7f6bad2817954dd7"></a> 当 `条件分支 (MajorMode == GMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == GMMA::Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cute-gemm@37f3a01e 第 281 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L281)

<a id="gate-50cab61d7db971c0"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@f3fde583 第 252 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L252)

<a id="gate-b9b9865fbd65f7aa"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@f3fde583 第 286 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L286)

<a id="gate-bc0fdeaa64abf573"></a> 当 `条件分支 (MajorMode == Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@df18f5e4 第 253 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L253)

<a id="gate-d9a443e444e1ef39"></a> 当 `条件分支 (MajorMode == Major::MN)，前项的 else 分支，条件分支 (MajorMode == Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@df18f5e4 第 288 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L288)

## mma_traits_sm90_gmma · `::layout_type`

<a id="gate-d5f2f5959272dbf7"></a> 同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L137)

<a id="gate-58d3a77aa6960497"></a> 同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L142)

<a id="gate-5be9c71e3ac5b312"></a> 同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@df18f5e4 第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L142)

<a id="gate-d8b0f79267899e90"></a> `M` 必须等于 `4`。 [cute-gemm@37f3a01e 第 136 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L136)

<a id="gate-d0f9ef1491acda41"></a> `M` 必须等于 `4`。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L141)

<a id="gate-0635646d5019d4bf"></a> `M` 必须等于 `4`。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L141)

<a id="gate-20120142cda0baf1"></a> `S` 必须等于 `3`。 [cute-gemm@37f3a01e 第 138 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L138)

<a id="gate-dd4976aa8c7437f6"></a> `S` 必须等于 `3`。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L143)

<a id="gate-5b9a0b98e85c3bb4"></a> `S` 必须等于 `3`。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L143)

<a id="gate-e57de9b4f42d5b17"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 128 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L128)

<a id="gate-b20675a842377f71"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L133)

<a id="gate-39b6993c7a3ef743"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 133 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L133)

## mma_traits_sm90_gmma · `::mma_unpack`

<a id="gate-18ef1548dc7e1dd7"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 399 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L399)

<a id="gate-5c30054c0ff8b060"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 397 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L397)

<a id="gate-b45ea39f1e852d1d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 400 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L400)

<a id="gate-f6d34a6329c09f8c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 398 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L398)

<a id="gate-70aa6666b09af5fc"></a> `TC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 401 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L401)

<a id="gate-90db8b9237feb80f"></a> `TC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 399 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L399)

<a id="gate-54f48f7c19fe921c"></a> `TD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 398 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L398)

<a id="gate-2d65d431f87dcd18"></a> `TD` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 396 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L396)

<a id="gate-1c8c2d4716f185f7"></a> `DLayout`、`CLayout` 必须满足“类型相同”。 [cutlass@f3fde583 第 410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L410)

<a id="gate-62ea6b8ded75e5e0"></a> `DLayout`、`CLayout` 必须满足“类型相同”。 [cutlass@df18f5e4 第 408 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L408)

<a id="gate-4e90f483eaa78a65"></a> `typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 409 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L409)

<a id="gate-bf950e3efdb42874"></a> `typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cutlass@df18f5e4 第 407 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L407)

<a id="gate-71a55efa380b942d"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@f3fde583 第 421 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L421)

<a id="gate-d4ad34a5e52bcce2"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@df18f5e4 第 419 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L419)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
