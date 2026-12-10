# SM90 gemm · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90 · `TileShape_MNK`

<a id="gate-a16ad65e46446953"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `64` 整除。 [cutlass@f3fde583 第 8818 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L8818)

<a id="gate-da0d37286961e47a"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `8` 整除。 [cutlass@f3fde583 第 1467 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L1467)

<a id="gate-6978514d0bb35636"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)` 生效时，`size<2>(TileShape_MNK{})` 可被 `8` 整除。 [cutlass@f3fde583 第 5954 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5954)

<a id="gate-5622bdabb07ee389"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 1150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L1150)

<a id="gate-117b247a72e71be0"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 2239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2239)

<a id="gate-75a051553a11a3c1"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 2587 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2587)

<a id="gate-5a4937ed50c96539"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 3393 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L3393)

<a id="gate-3a54a27bf0bc0914"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 4482 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4482)

<a id="gate-b3fe7d4a682b76e8"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 4830 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4830)

<a id="gate-05293df672c0a832"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 5637 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L5637)

<a id="gate-e1e2be685200c20e"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 6726 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L6726)

<a id="gate-56056f85fe77f2d1"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 7074 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7074)

<a id="gate-1ac202ba0eb8f57b"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 7881 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7881)

<a id="gate-f20c68c285eb506b"></a> 当 `条件分支 (is_same_v<ElementC, float>)，前项的 else 分支，条件分支 (is_same_v<ElementA, bfloat16_t> && is_same_v<ElementB, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, tfloat32_t> && is_same_v<ElementB, tfloat32_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e4m3_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<ElementA, float_e5m2_t> && is_same_v<ElementB, float_e5m2_t>)，前项的 else 分支` 生效时，`ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 8970 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L8970)

<a id="gate-fbed12164a216acf"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 9318 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9318)

<a id="gate-c4d5d8d130e833e2"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 2593 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2593)

<a id="gate-4efa91f691ef9d26"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 4836 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L4836)

<a id="gate-0b652d3562607971"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 7080 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L7080)

<a id="gate-42b73475e024297d"></a> `ElementC 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 9324 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L9324)

## mma_sm90_gmma · `::warpgroup_wait`

<a id="gate-2e768abe6f8f9d13"></a> 同时满足：（`N` 最小为 `0`）；（`N` 最大为 `7`）。 [cute-gemm@37f3a01e 第 61 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L61)

<a id="gate-4aad2fc69e64d685"></a> 同时满足：（`N` 最小为 `0`）；（`N` 最大为 `7`）。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L64)

## mma_sm90_gmma · `MMA_64x128x16_F16F16F16_RS`

<a id="gate-d08ac76a2734b09d"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 704 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L704)

## mma_sm90_gmma · `MMA_64x128x16_F32BF16BF16_RS`

<a id="gate-048f61ffe964df1a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2896 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L2896)

## mma_sm90_gmma · `MMA_64x128x16_F32F16F16_RS`

<a id="gate-f7732ca9f917a950"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1720 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L1720)

## mma_sm90_gmma · `MMA_64x16x16_F16F16F16_RS`

<a id="gate-671f5a7757fe38aa"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 281 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L281)

## mma_sm90_gmma · `MMA_64x16x16_F32BF16BF16_RS`

<a id="gate-00fd6d68091c6257"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2391 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L2391)

## mma_sm90_gmma · `MMA_64x16x16_F32F16F16_RS`

<a id="gate-0334634826d49e2a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L1215)

## mma_sm90_gmma · `MMA_64x192x16_F16F16F16_RS`

<a id="gate-ab2490f9845b9f94"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 839 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L839)

## mma_sm90_gmma · `MMA_64x192x16_F32BF16BF16_RS`

<a id="gate-3166ae1ed168767b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3081 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L3081)

## mma_sm90_gmma · `MMA_64x192x16_F32F16F16_RS`

<a id="gate-dd054f42eabef2e5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1905 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L1905)

## mma_sm90_gmma · `MMA_64x256x16_F16F16F16_RS`

<a id="gate-5286aab2df9ade7b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 994 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L994)

## mma_sm90_gmma · `MMA_64x256x16_F32BF16BF16_RS`

<a id="gate-632b265ab6a6f178"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L3306)

## mma_sm90_gmma · `MMA_64x256x16_F32F16F16_RS`

<a id="gate-97e9373e33282332"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L2130)

## mma_sm90_gmma · `MMA_64x32x16_F16F16F16_RS`

<a id="gate-72a574ac885b2951"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 374 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L374)

## mma_sm90_gmma · `MMA_64x32x16_F32BF16BF16_RS`

<a id="gate-a7f2382e0ce13a61"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2491 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L2491)

## mma_sm90_gmma · `MMA_64x32x16_F32F16F16_RS`

<a id="gate-4206136f17e2bb57"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1315 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L1315)

## mma_sm90_gmma · `MMA_64x64x16_F16F16F16_RS`

<a id="gate-2bc597a00449fcef"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 474 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L474)

## mma_sm90_gmma · `MMA_64x64x16_F32BF16BF16_RS`

<a id="gate-841679ebec32d31c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2606 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L2606)

## mma_sm90_gmma · `MMA_64x64x16_F32F16F16_RS`

<a id="gate-b2b1324101f4474e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1430 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L1430)

## mma_sm90_gmma · `MMA_64x8x16_F16F16F16_RS`

<a id="gate-de6f26381b9ed42f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L190)

## mma_sm90_gmma · `MMA_64x8x16_F32BF16BF16_RS`

<a id="gate-5e1f809585497399"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2298 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L2298)

## mma_sm90_gmma · `MMA_64x8x16_F32F16F16_RS`

<a id="gate-cc89b116e66e6bb5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L1122)

## mma_sm90_gmma · `MMA_64x96x16_F16F16F16_RS`

<a id="gate-02dd76c0f4d67210"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 584 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L584)

## mma_sm90_gmma · `MMA_64x96x16_F32BF16BF16_RS`

<a id="gate-a94339d2fa82d3d5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2741 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L2741)

## mma_sm90_gmma · `MMA_64x96x16_F32F16F16_RS`

<a id="gate-1b090399f9eaf37a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1565 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma.hpp#L1565)

## mma_sm90_gmma · `SM90_64x128x16_F16F16F16_RS`

<a id="gate-d027e70c4fb2836e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 684 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L684)

## mma_sm90_gmma · `SM90_64x128x16_F32BF16BF16_RS`

<a id="gate-1231e374680dda1b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 2844 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L2844)

## mma_sm90_gmma · `SM90_64x128x16_F32F16F16_RS`

<a id="gate-489802ea6a5fe939"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 1684 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L1684)

## mma_sm90_gmma · `SM90_64x16x16_F16F16F16_RS`

<a id="gate-817010a2d2af5b11"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 269 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L269)

## mma_sm90_gmma · `SM90_64x16x16_F32BF16BF16_RS`

<a id="gate-9907791181838cde"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 2347 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L2347)

## mma_sm90_gmma · `SM90_64x16x16_F32F16F16_RS`

<a id="gate-52182ca14f03e4c6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 1187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L1187)

## mma_sm90_gmma · `SM90_64x192x16_F16F16F16_RS`

<a id="gate-44646bfbb068e3c9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 817 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L817)

## mma_sm90_gmma · `SM90_64x192x16_F32BF16BF16_RS`

<a id="gate-bf1475730986706b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 3027 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L3027)

## mma_sm90_gmma · `SM90_64x192x16_F32F16F16_RS`

<a id="gate-ab4dc012a066c3b0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 1867 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L1867)

## mma_sm90_gmma · `SM90_64x256x16_F16F16F16_RS`

<a id="gate-c6f60d82d98d8ea1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 970 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L970)

## mma_sm90_gmma · `SM90_64x256x16_F32BF16BF16_RS`

<a id="gate-bf0471019ea4a387"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 3250 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L3250)

## mma_sm90_gmma · `SM90_64x256x16_F32F16F16_RS`

<a id="gate-aa0c6534c7ab6455"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 2090 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L2090)

## mma_sm90_gmma · `SM90_64x32x16_F16F16F16_RS`

<a id="gate-d8c77f1b6463f1b7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 360 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L360)

## mma_sm90_gmma · `SM90_64x32x16_F32BF16BF16_RS`

<a id="gate-72df0ffb655af8e1"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 2445 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L2445)

## mma_sm90_gmma · `SM90_64x32x16_F32F16F16_RS`

<a id="gate-61428b03ecbe9acc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 1285 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L1285)

## mma_sm90_gmma · `SM90_64x64x16_F16F16F16_RS`

<a id="gate-0a2f3c3e0d23a2ff"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 458 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L458)

## mma_sm90_gmma · `SM90_64x64x16_F32BF16BF16_RS`

<a id="gate-2d427d4741b1a890"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 2558 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L2558)

## mma_sm90_gmma · `SM90_64x64x16_F32F16F16_RS`

<a id="gate-c8858ebbe74277ea"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 1398 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L1398)

## mma_sm90_gmma · `SM90_64x8x16_F16F16F16_RS`

<a id="gate-2a89e6e02cca7c17"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 180 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L180)

## mma_sm90_gmma · `SM90_64x8x16_F32BF16BF16_RS`

<a id="gate-41b15e97a7f0c749"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 2256 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L2256)

## mma_sm90_gmma · `SM90_64x8x16_F32F16F16_RS`

<a id="gate-0b8267a09efe758f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 1096 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L1096)

## mma_sm90_gmma · `SM90_64x96x16_F16F16F16_RS`

<a id="gate-e292c5aaa54c72d3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 566 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L566)

## mma_sm90_gmma · `SM90_64x96x16_F32BF16BF16_RS`

<a id="gate-fd578845395992fa"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 2691 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L2691)

## mma_sm90_gmma · `SM90_64x96x16_F32F16F16_RS`

<a id="gate-4f4f2518bfb7e408"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cute-gemm@37f3a01e 第 1531 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/mma_sm90_gmma.hpp#L1531)

## mma_sm90_gmma_ext · `MMA_64x104x16_F16F16F16_RS`

<a id="gate-4438369b189d2518"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 859 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L859)

## mma_sm90_gmma_ext · `MMA_64x104x16_F32BF16BF16_RS`

<a id="gate-ddf3c3b9ab9e6d4a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8354 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L8354)

## mma_sm90_gmma_ext · `MMA_64x104x16_F32F16F16_RS`

<a id="gate-1a67f2347e1cc034"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L4154)

## mma_sm90_gmma_ext · `MMA_64x112x16_F16F16F16_RS`

<a id="gate-7f083b324d77c5ef"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 980 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L980)

## mma_sm90_gmma_ext · `MMA_64x112x16_F32BF16BF16_RS`

<a id="gate-09e4c63d0261fd2a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8507 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L8507)

## mma_sm90_gmma_ext · `MMA_64x112x16_F32F16F16_RS`

<a id="gate-f2e851c1e4c78084"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4307 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L4307)

## mma_sm90_gmma_ext · `MMA_64x120x16_F16F16F16_RS`

<a id="gate-04afcc555199aed7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L1103)

## mma_sm90_gmma_ext · `MMA_64x120x16_F32BF16BF16_RS`

<a id="gate-2ac02661a9904bd6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8665 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L8665)

## mma_sm90_gmma_ext · `MMA_64x120x16_F32F16F16_RS`

<a id="gate-266a68c38bef35c4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4465 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L4465)

## mma_sm90_gmma_ext · `MMA_64x136x16_F16F16F16_RS`

<a id="gate-9524e343f671e64c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L1231)

## mma_sm90_gmma_ext · `MMA_64x136x16_F32BF16BF16_RS`

<a id="gate-76ddac931aabf08f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8831 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L8831)

## mma_sm90_gmma_ext · `MMA_64x136x16_F32F16F16_RS`

<a id="gate-fee7267e377ff704"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4631 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L4631)

## mma_sm90_gmma_ext · `MMA_64x144x16_F16F16F16_RS`

<a id="gate-1c9b58b7b54452c4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L1362)

## mma_sm90_gmma_ext · `MMA_64x144x16_F32BF16BF16_RS`

<a id="gate-052dbfb01c8f3476"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9004 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L9004)

## mma_sm90_gmma_ext · `MMA_64x144x16_F32F16F16_RS`

<a id="gate-1b72c26a4d3f0019"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4804 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L4804)

## mma_sm90_gmma_ext · `MMA_64x152x16_F16F16F16_RS`

<a id="gate-168ffe96560bd5be"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1495 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L1495)

## mma_sm90_gmma_ext · `MMA_64x152x16_F32BF16BF16_RS`

<a id="gate-a295df514d8dbca0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L9182)

## mma_sm90_gmma_ext · `MMA_64x152x16_F32F16F16_RS`

<a id="gate-dfe6a524d5e609f6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4982 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L4982)

## mma_sm90_gmma_ext · `MMA_64x160x16_F16F16F16_RS`

<a id="gate-9ef644be625b7691"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1630 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L1630)

## mma_sm90_gmma_ext · `MMA_64x160x16_F32BF16BF16_RS`

<a id="gate-71677c9b9d4a6b1f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L9365)

## mma_sm90_gmma_ext · `MMA_64x160x16_F32F16F16_RS`

<a id="gate-83762702598239d5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L5165)

## mma_sm90_gmma_ext · `MMA_64x168x16_F16F16F16_RS`

<a id="gate-f7d9068cf4688803"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1768 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L1768)

## mma_sm90_gmma_ext · `MMA_64x168x16_F32BF16BF16_RS`

<a id="gate-d589b3393be6fec3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9553 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L9553)

## mma_sm90_gmma_ext · `MMA_64x168x16_F32F16F16_RS`

<a id="gate-448b012f70fa53f4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L5353)

## mma_sm90_gmma_ext · `MMA_64x176x16_F16F16F16_RS`

<a id="gate-b377908ed0ac928e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1909 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L1909)

## mma_sm90_gmma_ext · `MMA_64x176x16_F32BF16BF16_RS`

<a id="gate-39306aeb24ecd2a6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9746 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L9746)

## mma_sm90_gmma_ext · `MMA_64x176x16_F32F16F16_RS`

<a id="gate-2e899cc17849a7c0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5546 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L5546)

## mma_sm90_gmma_ext · `MMA_64x184x16_F16F16F16_RS`

<a id="gate-db2101f431bbacca"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2052 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L2052)

## mma_sm90_gmma_ext · `MMA_64x184x16_F32BF16BF16_RS`

<a id="gate-ff24939ecb4e65d0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9944 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L9944)

## mma_sm90_gmma_ext · `MMA_64x184x16_F32F16F16_RS`

<a id="gate-c853beae32611554"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5744 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L5744)

## mma_sm90_gmma_ext · `MMA_64x200x16_F16F16F16_RS`

<a id="gate-9c9c15fbe8046350"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L2200)

## mma_sm90_gmma_ext · `MMA_64x200x16_F32BF16BF16_RS`

<a id="gate-c5f3cebd239e24bd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L10150)

## mma_sm90_gmma_ext · `MMA_64x200x16_F32F16F16_RS`

<a id="gate-c38271408454559d"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5950 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L5950)

## mma_sm90_gmma_ext · `MMA_64x208x16_F16F16F16_RS`

<a id="gate-c7ade815fbf92a8a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2351 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L2351)

## mma_sm90_gmma_ext · `MMA_64x208x16_F32BF16BF16_RS`

<a id="gate-beb1b1027d315a70"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10363 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L10363)

## mma_sm90_gmma_ext · `MMA_64x208x16_F32F16F16_RS`

<a id="gate-8c5f43f5876119c6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L6163)

## mma_sm90_gmma_ext · `MMA_64x216x16_F16F16F16_RS`

<a id="gate-2da485a3d430a0d0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2504 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L2504)

## mma_sm90_gmma_ext · `MMA_64x216x16_F32BF16BF16_RS`

<a id="gate-18c6028a262c05e6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10581 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L10581)

## mma_sm90_gmma_ext · `MMA_64x216x16_F32F16F16_RS`

<a id="gate-315740536372de50"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6381 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L6381)

## mma_sm90_gmma_ext · `MMA_64x224x16_F16F16F16_RS`

<a id="gate-8f481711ffea76da"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2659 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L2659)

## mma_sm90_gmma_ext · `MMA_64x224x16_F32BF16BF16_RS`

<a id="gate-e35ec09a96590e8c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10804 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L10804)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
