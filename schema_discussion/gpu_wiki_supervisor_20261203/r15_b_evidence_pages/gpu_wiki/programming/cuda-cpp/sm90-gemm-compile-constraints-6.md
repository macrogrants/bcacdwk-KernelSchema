# SM90 gemm · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm90_gmma_ext · `MMA_64x224x16_F32F16F16_RS`

<a id="gate-9214795f08344c55"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6604 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L6604)

## mma_sm90_gmma_ext · `MMA_64x232x16_F16F16F16_RS`

<a id="gate-6d78b13611a3d1f6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2817 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L2817)

## mma_sm90_gmma_ext · `MMA_64x232x16_F32BF16BF16_RS`

<a id="gate-5c60ffc27897b6ff"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11032 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L11032)

## mma_sm90_gmma_ext · `MMA_64x232x16_F32F16F16_RS`

<a id="gate-b4789ca7c48d78a7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6832 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L6832)

## mma_sm90_gmma_ext · `MMA_64x240x16_F16F16F16_RS`

<a id="gate-0f0b8b1a244e80a0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2978 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L2978)

## mma_sm90_gmma_ext · `MMA_64x240x16_F32BF16BF16_RS`

<a id="gate-b94e732ffb885534"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11265 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L11265)

## mma_sm90_gmma_ext · `MMA_64x240x16_F32F16F16_RS`

<a id="gate-5256d128953d9071"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7065 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L7065)

## mma_sm90_gmma_ext · `MMA_64x248x16_F16F16F16_RS`

<a id="gate-0ccf0c52a4c39c3c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L3141)

## mma_sm90_gmma_ext · `MMA_64x248x16_F32BF16BF16_RS`

<a id="gate-c9cf00c915d26deb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 11503 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L11503)

## mma_sm90_gmma_ext · `MMA_64x248x16_F32F16F16_RS`

<a id="gate-bd4a213954753a5b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7303 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L7303)

## mma_sm90_gmma_ext · `MMA_64x24x16_F16F16F16_RS`

<a id="gate-4725d3683f7869f8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L107)

## mma_sm90_gmma_ext · `MMA_64x24x16_F32BF16BF16_RS`

<a id="gate-444aaee53c6e0bf3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7474 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L7474)

## mma_sm90_gmma_ext · `MMA_64x24x16_F32F16F16_RS`

<a id="gate-437ec3f4c65773bd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3274 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L3274)

## mma_sm90_gmma_ext · `MMA_64x40x16_F16F16F16_RS`

<a id="gate-8bc0fbe48742319e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L205)

## mma_sm90_gmma_ext · `MMA_64x40x16_F32BF16BF16_RS`

<a id="gate-ff8e349a02111954"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7580 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L7580)

## mma_sm90_gmma_ext · `MMA_64x40x16_F32F16F16_RS`

<a id="gate-fd159d72d9170b7f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3380 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L3380)

## mma_sm90_gmma_ext · `MMA_64x48x16_F16F16F16_RS`

<a id="gate-34481be9894e5a0a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L306)

## mma_sm90_gmma_ext · `MMA_64x48x16_F32BF16BF16_RS`

<a id="gate-b90e799206239a7c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7693 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L7693)

## mma_sm90_gmma_ext · `MMA_64x48x16_F32F16F16_RS`

<a id="gate-096b7768dd0ee6d2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3493 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L3493)

## mma_sm90_gmma_ext · `MMA_64x56x16_F16F16F16_RS`

<a id="gate-e3af8e010a378640"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 409 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L409)

## mma_sm90_gmma_ext · `MMA_64x56x16_F32BF16BF16_RS`

<a id="gate-f2b40f4d98f05c07"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7811 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L7811)

## mma_sm90_gmma_ext · `MMA_64x56x16_F32F16F16_RS`

<a id="gate-06c5cfc28322c344"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3611 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L3611)

## mma_sm90_gmma_ext · `MMA_64x72x16_F16F16F16_RS`

<a id="gate-d1b998ec03c568a2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 517 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L517)

## mma_sm90_gmma_ext · `MMA_64x72x16_F32BF16BF16_RS`

<a id="gate-01117669c497e170"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 7937 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L7937)

## mma_sm90_gmma_ext · `MMA_64x72x16_F32F16F16_RS`

<a id="gate-d2bd3b5fdb16cd59"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3737 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L3737)

## mma_sm90_gmma_ext · `MMA_64x80x16_F16F16F16_RS`

<a id="gate-6ba976b09c9e87a8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 628 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L628)

## mma_sm90_gmma_ext · `MMA_64x80x16_F32BF16BF16_RS`

<a id="gate-996ff1ec564c2165"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8070 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L8070)

## mma_sm90_gmma_ext · `MMA_64x80x16_F32F16F16_RS`

<a id="gate-4c284246213ad260"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3870 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L3870)

## mma_sm90_gmma_ext · `MMA_64x88x16_F16F16F16_RS`

<a id="gate-44e11df24ac7ac99"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 741 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L741)

## mma_sm90_gmma_ext · `MMA_64x88x16_F32BF16BF16_RS`

<a id="gate-ee919f0ce411abeb"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L8208)

## mma_sm90_gmma_ext · `MMA_64x88x16_F32F16F16_RS`

<a id="gate-587f95faa4c3ad53"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4008 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_ext.hpp#L4008)

## mma_sm90_gmma_sparse · `GMMA_64x128x32_F16F16F16_RS`

<a id="gate-04002df167924c3b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 676 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L676)

<a id="gate-7d3318c6541f55d0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 674 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L674)

## mma_sm90_gmma_sparse · `GMMA_64x128x32_F32BF16BF16_RS`

<a id="gate-672fac248674ad0f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3028 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3028)

<a id="gate-f1001d75a9d77f23"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 3026 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3026)

## mma_sm90_gmma_sparse · `GMMA_64x128x32_F32F16F16_RS`

<a id="gate-5cb80d0bebf3f2e2"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1772 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1772)

<a id="gate-e3fe420f184615d8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 1770 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1770)

## mma_sm90_gmma_sparse · `GMMA_64x16x32_F16F16F16_RS`

<a id="gate-3f535881b2f208e9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L213)

<a id="gate-64ce878fdb4604ac"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L211)

## mma_sm90_gmma_sparse · `GMMA_64x16x32_F32BF16BF16_RS`

<a id="gate-2e4d29f207a1aa3e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2483)

<a id="gate-5bc5af55fe5ec720"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 2481 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2481)

## mma_sm90_gmma_sparse · `GMMA_64x16x32_F32F16F16_RS`

<a id="gate-d7c32c4fff1937ce"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1227 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1227)

<a id="gate-c6acb18266fe2e6b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 1225 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1225)

## mma_sm90_gmma_sparse · `GMMA_64x192x32_F16F16F16_RS`

<a id="gate-a1e951fb9614e1bd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 821 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L821)

<a id="gate-fcffaa8e0755852e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 819 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L819)

## mma_sm90_gmma_sparse · `GMMA_64x192x32_F32BF16BF16_RS`

<a id="gate-8d67f2f6f740c337"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3223)

<a id="gate-bc895e5e83541a9f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 3221 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3221)

## mma_sm90_gmma_sparse · `GMMA_64x192x32_F32F16F16_RS`

<a id="gate-d73ed1d94c1cb59c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1967 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1967)

<a id="gate-4f34dd2345a268e6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 1965 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1965)

## mma_sm90_gmma_sparse · `GMMA_64x256x32_F16F16F16_RS`

<a id="gate-936e39061662cc6f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 986 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L986)

<a id="gate-287c1271e9931f74"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 984 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L984)

## mma_sm90_gmma_sparse · `GMMA_64x256x32_F32BF16BF16_RS`

<a id="gate-66335392d20cae84"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 3458 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3458)

<a id="gate-8e977bac11b520a3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 3456 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3456)

## mma_sm90_gmma_sparse · `GMMA_64x256x32_F32F16F16_RS`

<a id="gate-572a738c4d353820"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2202)

<a id="gate-2098948505a82a84"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 2200 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2200)

## mma_sm90_gmma_sparse · `GMMA_64x32x32_F16F16F16_RS`

<a id="gate-1c45c9fe1ff0cf8c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 316 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L316)

<a id="gate-d2e358f24a3a4e65"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 314 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L314)

## mma_sm90_gmma_sparse · `GMMA_64x32x32_F32BF16BF16_RS`

<a id="gate-ee2a5d37e286b8dc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2593 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2593)

<a id="gate-9e4de5cb37227dfa"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 2591 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2591)

## mma_sm90_gmma_sparse · `GMMA_64x32x32_F32F16F16_RS`

<a id="gate-e2f3eab7572899c9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1337 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1337)

<a id="gate-1beda4e3886658d7"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 1335 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1335)

## mma_sm90_gmma_sparse · `GMMA_64x64x32_F16F16F16_RS`

<a id="gate-d8deecce3be0a073"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 426 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L426)

<a id="gate-939b1a6942e210b0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 424 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L424)

## mma_sm90_gmma_sparse · `GMMA_64x64x32_F32BF16BF16_RS`

<a id="gate-3524b9dfebde6171"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2718 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2718)

<a id="gate-5347a70ad2176454"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 2716 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2716)

## mma_sm90_gmma_sparse · `GMMA_64x64x32_F32F16F16_RS`

<a id="gate-495f40f8e77df4fd"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1462 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1462)

<a id="gate-1bd7ad91d7bfa209"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 1460 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1460)

## mma_sm90_gmma_sparse · `GMMA_64x8x32_F16F16F16_RS`

<a id="gate-acc2122ad58c4a35"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L112)

<a id="gate-1b20699bb6d6839e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 110 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L110)

## mma_sm90_gmma_sparse · `GMMA_64x8x32_F32BF16BF16_RS`

<a id="gate-dcc41def54f9b417"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2380 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2380)

<a id="gate-cdbe445edf6cabed"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 2378 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2378)

## mma_sm90_gmma_sparse · `GMMA_64x8x32_F32F16F16_RS`

<a id="gate-701d79349d0bc154"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1124)

<a id="gate-b2b20397cc939634"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 1122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1122)

## mma_sm90_gmma_sparse · `GMMA_64x96x32_F16F16F16_RS`

<a id="gate-50f48b7316d002ba"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 546 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L546)

<a id="gate-7178004f61ca6cf6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 544 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L544)

## mma_sm90_gmma_sparse · `GMMA_64x96x32_F32BF16BF16_RS`

<a id="gate-643b5dc21098958f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2863 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2863)

<a id="gate-3c43d202743e2ee4"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 2861 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2861)

## mma_sm90_gmma_sparse · `GMMA_64x96x32_F32F16F16_RS`

<a id="gate-b95d0272ea80ff14"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1607 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1607)

<a id="gate-b88ce4054c8d8e27"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@df18f5e4 第 1605 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1605)

## mma_sm90_gmma_sparse_ext · `GMMA_64x104x32_F16F16F16_RS`

<a id="gate-fae7e0bc1394245f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 936 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L936)

## mma_sm90_gmma_sparse_ext · `GMMA_64x104x32_F32BF16BF16_RS`

<a id="gate-0e49659556cf1b82"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 8911 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8911)

## mma_sm90_gmma_sparse_ext · `GMMA_64x104x32_F32F16F16_RS`

<a id="gate-669b3ebe85301181"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4471 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4471)

## mma_sm90_gmma_sparse_ext · `GMMA_64x112x32_F16F16F16_RS`

<a id="gate-50f17bf774acb1ac"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1067 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1067)

## mma_sm90_gmma_sparse_ext · `GMMA_64x112x32_F32BF16BF16_RS`

<a id="gate-135868d9be5c0da9"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9074 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9074)

## mma_sm90_gmma_sparse_ext · `GMMA_64x112x32_F32F16F16_RS`

<a id="gate-5b43296763194f8e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4634 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4634)

## mma_sm90_gmma_sparse_ext · `GMMA_64x120x32_F16F16F16_RS`

<a id="gate-688b805e5130e9e5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1200)

## mma_sm90_gmma_sparse_ext · `GMMA_64x120x32_F32BF16BF16_RS`

<a id="gate-e72ccde63a2d93f8"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9242)

## mma_sm90_gmma_sparse_ext · `GMMA_64x120x32_F32F16F16_RS`

<a id="gate-800a978aa762166c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4802 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4802)

## mma_sm90_gmma_sparse_ext · `GMMA_64x136x32_F16F16F16_RS`

<a id="gate-cf0e5046c1c9afa3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1338 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1338)

## mma_sm90_gmma_sparse_ext · `GMMA_64x136x32_F32BF16BF16_RS`

<a id="gate-9086b8d9285dc25f"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9418 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9418)

## mma_sm90_gmma_sparse_ext · `GMMA_64x136x32_F32F16F16_RS`

<a id="gate-4c8a9d1bbcd325d0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 4978 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4978)

## mma_sm90_gmma_sparse_ext · `GMMA_64x144x32_F16F16F16_RS`

<a id="gate-a39a1aa067ef8cb5"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1479 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1479)

## mma_sm90_gmma_sparse_ext · `GMMA_64x144x32_F32BF16BF16_RS`

<a id="gate-0904ddddfd066a6b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9601 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9601)

## mma_sm90_gmma_sparse_ext · `GMMA_64x144x32_F32F16F16_RS`

<a id="gate-31238b242585557a"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5161)

## mma_sm90_gmma_sparse_ext · `GMMA_64x152x32_F16F16F16_RS`

<a id="gate-400f6b8b4ac3141c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1622 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1622)

## mma_sm90_gmma_sparse_ext · `GMMA_64x152x32_F32BF16BF16_RS`

<a id="gate-167190fa3d8677dc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9789 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9789)

## mma_sm90_gmma_sparse_ext · `GMMA_64x152x32_F32F16F16_RS`

<a id="gate-c39bb42f5a649d01"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5349)

## mma_sm90_gmma_sparse_ext · `GMMA_64x160x32_F16F16F16_RS`

<a id="gate-fb44a9edbbb2f1f3"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1767 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1767)

## mma_sm90_gmma_sparse_ext · `GMMA_64x160x32_F32BF16BF16_RS`

<a id="gate-3d06b16b6235fdbc"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 9982 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9982)

## mma_sm90_gmma_sparse_ext · `GMMA_64x160x32_F32F16F16_RS`

<a id="gate-82ecc43ffd6499f6"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5542 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5542)

## mma_sm90_gmma_sparse_ext · `GMMA_64x168x32_F16F16F16_RS`

<a id="gate-3bb8094ff1ff0db0"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 1915 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1915)

## mma_sm90_gmma_sparse_ext · `GMMA_64x168x32_F32BF16BF16_RS`

<a id="gate-79aaccfea679c32c"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10180)

## mma_sm90_gmma_sparse_ext · `GMMA_64x168x32_F32F16F16_RS`

<a id="gate-bcbfac649a865046"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5740 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5740)

## mma_sm90_gmma_sparse_ext · `GMMA_64x176x32_F16F16F16_RS`

<a id="gate-b8556b26ee70a98b"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2066 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2066)

## mma_sm90_gmma_sparse_ext · `GMMA_64x176x32_F32BF16BF16_RS`

<a id="gate-c4815694d1cc2d04"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10383 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10383)

## mma_sm90_gmma_sparse_ext · `GMMA_64x176x32_F32F16F16_RS`

<a id="gate-fd679e5e94adec69"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 5943 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5943)

## mma_sm90_gmma_sparse_ext · `GMMA_64x184x32_F16F16F16_RS`

<a id="gate-c4a8e3751bb8ad73"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2219)

## mma_sm90_gmma_sparse_ext · `GMMA_64x184x32_F32BF16BF16_RS`

<a id="gate-b377c58eee8fcb3e"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 10591 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10591)

## mma_sm90_gmma_sparse_ext · `GMMA_64x184x32_F32F16F16_RS`

<a id="gate-513b9f0ff7d7c102"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 6151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6151)

## mma_sm90_gmma_sparse_ext · `GMMA_64x200x32_F16F16F16_RS`

<a id="gate-7bdf1ab42d077c61"></a> `tnspA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2377)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
