# SM90 collective · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_common · `::rs_smem_selector`

<a id="gate-5d821eb774a625ee"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) == 4)，条件分支 (is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{})` 必须等于 `0`。 [cute-gemm@37f3a01e 第 185 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L185)

<a id="gate-1f2c3f2e4821904c"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L192)

<a id="gate-2480dd109048b23d"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 192 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L192)

<a id="gate-eaeff072ff7ebe4e"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L192)

<a id="gate-e480369973e19be0"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，条件分支 (is_ws_transposed_B)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L192)

<a id="gate-c41ae6e6c918c2a9"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) == 4)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 235 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L235)

<a id="gate-72e1976a8aab7eff"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 242 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L242)

<a id="gate-de6a01cbc0aba57e"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 242 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L242)

<a id="gate-3d20cabeb0cc39f7"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L242)

<a id="gate-374fc480d8c97744"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (sizeof(ElementType) % 4 == 0)，前项的 else 分支，条件分支 (sizeof(ElementType) == 1 &#124;&#124; sizeof(ElementType) == 2)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 242 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L242)

## sm90_common · `::sm90_cluster_shape_to_im2col_tma_atom`

<a id="gate-e14d06d907aa6041"></a> `unimodal_cluster_shape 的秩` 必须等于 `1`。 [cutlass@e8ecfad7 第 50 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_common.inl#L50)

<a id="gate-8dab5e900fc7c399"></a> `unimodal_cluster_shape 的秩` 必须等于 `1`。 [cutlass@f3fde583 第 50 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_common.inl#L50)

## sm90_common · `::sm90_cluster_shape_to_tma_atom`

<a id="gate-596947d16f469dd5"></a> `rank(UnimodalClusterShape{})` 必须等于 `1`。 [cute-gemm@37f3a01e 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L111)

<a id="gate-a16d796602e2e09e"></a> `rank(UnimodalClusterShape{})` 必须等于 `1`。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L116)

<a id="gate-443cf265217dd1f7"></a> `rank(UnimodalClusterShape{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L116)

<a id="gate-7d6615fcc2214791"></a> `rank(UnimodalClusterShape{})` 必须等于 `1`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L116)

<a id="gate-ecb2cdfe8f686416"></a> `rank(UnimodalClusterShape{})` 必须等于 `1`。 [cutlass@df18f5e4 第 116 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L116)

## sm90_common · `::ss_smem_selector`

<a id="gate-4a96981d0be43a2b"></a> `BLK_K0` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 272 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L272)

<a id="gate-2f74dc51f273037c"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L281)

<a id="gate-eb65249014361946"></a> `BLK_K0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 281 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L281)

<a id="gate-76fa40d43eb3b628"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@f3fde583 第 281 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L281)

<a id="gate-ba3d3e174ca7acc7"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@df18f5e4 第 281 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L281)

<a id="gate-964492dd4f71206e"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cute-gemm@37f3a01e 第 307 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L307)

<a id="gate-a50d45f29b72d980"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 321 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L321)

<a id="gate-7034b9788cadd4e1"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 315 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L315)

<a id="gate-ca702b8d62868745"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 315 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L315)

<a id="gate-2455cb7ff3b356df"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 315 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L315)

<a id="gate-255a8ca67b6171c1"></a> `BLK_MN0` 可被 `8` 整除。 [cute-gemm@37f3a01e 第 271 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L271)

<a id="gate-2058e5f57c17b4b5"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L280)

<a id="gate-20d7c3a153af0072"></a> `BLK_MN0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 280 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L280)

<a id="gate-a98efa69baf90042"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@f3fde583 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L280)

<a id="gate-8afa92dffda34131"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@df18f5e4 第 280 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L280)

<a id="gate-3739d4a057db6a84"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cute-gemm@37f3a01e 第 289 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L289)

<a id="gate-7a5370339e576541"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 297 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L297)

<a id="gate-441751e9bad7d669"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 297 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L297)

<a id="gate-03c76c3a97e2a8f2"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 297 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L297)

<a id="gate-5402e831a557c698"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (size(BLK_MN{}) % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`size(BLK_MN{}) % size<0>(GMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L303)

## sm90_common · `::ss_smem_selector_sparse`

<a id="gate-ac1ab7ea1a1d1b17"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L343)

<a id="gate-5d7fabb51ab55de2"></a> `BLK_K0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 337 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L337)

<a id="gate-e038b6ce459a324b"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@f3fde583 第 337 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L337)

<a id="gate-ba3d0af5f53f1012"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@df18f5e4 第 337 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L337)

<a id="gate-ff3df4a54d873135"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L377)

<a id="gate-f6c54da82f88b61a"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 371 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L371)

<a id="gate-b2f5e9be11032802"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@f3fde583 第 371 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L371)

<a id="gate-2aa48d153cf485fe"></a> 当 `条件分支 (major == GMMA::Major::MN)，前项的 else 分支，条件分支 (major == GMMA::Major::K)，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(GMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 371 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L371)

<a id="gate-8cbf04cff7472be6"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 342 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L342)

<a id="gate-a7115398f12ffa9c"></a> `BLK_MN0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 336 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L336)

<a id="gate-95b5cbaa32c760bb"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@f3fde583 第 336 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L336)

<a id="gate-46124b9ab38fa332"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@df18f5e4 第 336 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L336)

<a id="gate-443d8b93eeea6388"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 359 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L359)

<a id="gate-e466f662fd9e3192"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 353 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L353)

<a id="gate-d4b9f113335ff201"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L353)

<a id="gate-4f0b5620fb3210ba"></a> 当 `条件分支 (major == GMMA::Major::MN)，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(GMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 353 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L353)

## sm90_gmma_builder · `::compute_stage_count_or_override_single_affine_transformed_input`

<a id="gate-d93068384ef9f019"></a> `scale_bytes` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 114 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L114)

<a id="gate-866d6e657bb0a449"></a> `scale_bytes` 可被 `128` 整除。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L148)

<a id="gate-945f55d408002fde"></a> `scale_bytes` 可被 `128` 整除。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L141)

<a id="gate-149b40132739730c"></a> `scale_bytes` 可被 `128` 整除。 [cutlass@71275920 第 148 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L148)

<a id="gate-6501f4a8d36f7e35"></a> `scale_bytes` 可被 `128` 整除。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L141)

<a id="gate-6b6086d5eabe9c99"></a> `zero_bytes` 可被 `128` 整除。 [cute-gemm@37f3a01e 第 115 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L115)

<a id="gate-049e0978f0a2d211"></a> `zero_bytes` 可被 `128` 整除。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L149)

<a id="gate-9acabae95160bcc2"></a> `zero_bytes` 可被 `128` 整除。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L142)

<a id="gate-5233598d7daebf3f"></a> `zero_bytes` 可被 `128` 整除。 [cutlass@71275920 第 149 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L149)

<a id="gate-c07b46011bd20c38"></a> `zero_bytes` 可被 `128` 整除。 [cutlass@df18f5e4 第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L142)

## sm90_gmma_builder · `CollectiveBuilder`

<a id="gate-989ef750e66841a9"></a> 以下任选一项：（`IsFP8Input` 必须为假）；（同时满足：（`IsFP8Input` 必须为真）；（`IsArrayOfPointersGemm` 必须为假））。 [cute-gemm@37f3a01e 第 201 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L201)

<a id="gate-1915e7f721c521ca"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`IsWarpSpecializedTransposeB` 必须为假）。 [cutlass@e8ecfad7 第 416 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L416)

<a id="gate-7f4aa0e6b16af214"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`IsWarpSpecializedTransposeB` 必须为假）。 [cutlass@f3fde583 第 409 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L409)

<a id="gate-bbbdfbc89003697d"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`IsWarpSpecializedTransposeB` 必须为假）。 [cutlass@71275920 第 416 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L416)

<a id="gate-7f048b60f6c7bf4a"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`IsWarpSpecializedTransposeB` 必须为假）。 [cutlass@df18f5e4 第 407 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L407)

<a id="gate-5f386d575302b28a"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（以下任选一项：（`ElementA_>::value ^ cute::is_tuple<ElementB_` 必须满足元组类型条件）；（同时满足：（`NeitherIsTuple` 必须为真）；（`sizeof_bits<ElementA>::value` 必须不同于 `sizeof_bits<ElementB>::value`）））。 [cutlass@e8ecfad7 第 372 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L372)

<a id="gate-7652fe3e897ea3a1"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（以下任选一项：（`ElementA_>::value ^ cute::is_tuple<ElementB_` 必须满足元组类型条件）；（同时满足：（`NeitherIsTuple` 必须为真）；（`sizeof_bits<ElementA>::value` 必须不同于 `sizeof_bits<ElementB>::value`）））。 [cutlass@f3fde583 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L365)

<a id="gate-cbea39b25804f93c"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（以下任选一项：（`ElementA_>::value ^ cute::is_tuple<ElementB_` 必须满足元组类型条件）；（同时满足：（`NeitherIsTuple` 必须为真）；（`sizeof_bits<ElementA>::value` 必须不同于 `sizeof_bits<ElementB>::value`）））。 [cutlass@71275920 第 372 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L372)

<a id="gate-a9dc96f1fe2b9188"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（以下任选一项：（`ElementA_>::value ^ cute::is_tuple<ElementB_` 必须满足元组类型条件）；（同时满足：（`NeitherIsTuple` 必须为真）；（`sizeof_bits<ElementA>::value` 必须不同于 `sizeof_bits<ElementB>::value`）））。 [cutlass@df18f5e4 第 363 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L363)

<a id="gate-b8a1395802f13be9"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`TiledMmaGmmaMajorB` 必须等于 `GMMA::Major::K`）；（`sizeof_bits<RealElementB>::value` 必须等于 `16`）。 [cutlass@e8ecfad7 第 432 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L432)

<a id="gate-d7308abd98116064"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`TiledMmaGmmaMajorB` 必须等于 `GMMA::Major::K`）；（`sizeof_bits<RealElementB>::value` 必须等于 `16`）。 [cutlass@f3fde583 第 425 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L425)

<a id="gate-2df8072a0b711140"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`TiledMmaGmmaMajorB` 必须等于 `GMMA::Major::K`）；（`sizeof_bits<RealElementB>::value` 必须等于 `16`）。 [cutlass@71275920 第 432 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L432)

<a id="gate-1db6dc52b53f2b6f"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`TiledMmaGmmaMajorB` 必须等于 `GMMA::Major::K`）；（`sizeof_bits<RealElementB>::value` 必须等于 `16`）。 [cutlass@df18f5e4 第 423 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L423)

<a id="gate-935ccdb89fca4472"></a> `IsWarpSpecializedTransposeB` 必须为假。 [cute-gemm@37f3a01e 第 425 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L425)

<a id="gate-df370cc1f5bd00ea"></a> 以下任选一项：（同时满足：（`KernelSchedule`、`KernelTmaWarpSpecializedSchedule` 必须满足“类型相同”）；（`IsMixedWidthInput` 必须为真））；（`IsMixedWidthInput` 必须为假）。 [cute-gemm@37f3a01e 第 986 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L986)

<a id="gate-283b7ff8db37dbad"></a> 以下任选一项：（同时满足：（`KernelSchedule`、`KernelTmaWarpSpecializedSchedule` 必须满足“类型相同”）；（`IsMixedWidthInput` 必须为真））；（`IsMixedWidthInput` 必须为假）。 [cutlass@e8ecfad7 第 1030 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1030)

<a id="gate-63f3155af3af6aca"></a> 以下任选一项：（同时满足：（`KernelSchedule`、`KernelTmaWarpSpecializedSchedule` 必须满足“类型相同”）；（`IsMixedWidthInput` 必须为真））；（`IsMixedWidthInput` 必须为假）。 [cutlass@f3fde583 第 1023 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1023)

<a id="gate-8e63e758153cd3e1"></a> 以下任选一项：（同时满足：（`KernelSchedule`、`KernelTmaWarpSpecializedSchedule` 必须满足“类型相同”）；（`IsMixedWidthInput` 必须为真））；（`IsMixedWidthInput` 必须为假）。 [cutlass@71275920 第 1030 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1030)

<a id="gate-c9eb88d325a656c5"></a> 以下任选一项：（同时满足：（`KernelSchedule`、`KernelTmaWarpSpecializedSchedule` 必须满足“类型相同”）；（`IsMixedWidthInput` 必须为真））；（`IsMixedWidthInput` 必须为假）。 [cutlass@df18f5e4 第 1017 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1017)

<a id="gate-28d24d993dcf684b"></a> `(size<0>(TileShape_MNK{}) % ScaleGranularityM)` 必须等于 `0`。 [cutlass@e8ecfad7 第 1151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1151)

<a id="gate-bc86851745b5cabb"></a> `(size<0>(TileShape_MNK{}) % ScaleGranularityM)` 必须等于 `0`。 [cutlass@f3fde583 第 1143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1143)

<a id="gate-aa82cbd021955423"></a> `(size<0>(TileShape_MNK{}) % ScaleGranularityM)` 必须等于 `0`。 [cutlass@71275920 第 1151 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1151)

<a id="gate-d94acdc47cad3761"></a> `(size<0>(TileShape_MNK{}) % ScaleGranularityM)` 必须等于 `0`。 [cutlass@df18f5e4 第 1122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1122)

<a id="gate-c3f9eebe2d5c4f60"></a> `(size<1>(TileShape_MNK{}) % ScaleGranularityN)` 必须等于 `0`。 [cutlass@e8ecfad7 第 1152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1152)

<a id="gate-57ea6fdc004c7609"></a> `(size<1>(TileShape_MNK{}) % ScaleGranularityN)` 必须等于 `0`。 [cutlass@f3fde583 第 1144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1144)

<a id="gate-73ffaec02d6db90d"></a> `(size<1>(TileShape_MNK{}) % ScaleGranularityN)` 必须等于 `0`。 [cutlass@71275920 第 1152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1152)

<a id="gate-395e1de364388379"></a> `(size<1>(TileShape_MNK{}) % ScaleGranularityN)` 必须等于 `0`。 [cutlass@df18f5e4 第 1123 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1123)

<a id="gate-ae15d6e9d97ba659"></a> `IsFP8Input` 必须为真。 [cutlass@e8ecfad7 第 1115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1115)

<a id="gate-3617cbb1d9549a1b"></a> `IsFP8Input` 必须为真。 [cutlass@f3fde583 第 1108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1108)

<a id="gate-6a5c96f801420516"></a> `IsFP8Input` 必须为真。 [cutlass@71275920 第 1115 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1115)

<a id="gate-802c1d4fd85d19ff"></a> `IsFP8Input` 必须为真。 [cutlass@df18f5e4 第 1088 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1088)

<a id="gate-6632e853b21acba0"></a> 以下任选一项：（`IsMixedInput` 必须为真）；（`IsArrayOfPointersGemm` 必须为假）。 [cutlass@e8ecfad7 第 366 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L366)

<a id="gate-30415af43c3f1e3b"></a> 以下任选一项：（`IsMixedInput` 必须为真）；（`IsArrayOfPointersGemm` 必须为假）。 [cutlass@f3fde583 第 359 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L359)

<a id="gate-c1c253cf74562667"></a> 以下任选一项：（`IsMixedInput` 必须为真）；（`IsArrayOfPointersGemm` 必须为假）。 [cutlass@71275920 第 366 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L366)

<a id="gate-6895fc4c86bb22f9"></a> 以下任选一项：（`IsMixedInput` 必须为真）；（`IsArrayOfPointersGemm` 必须为假）。 [cutlass@df18f5e4 第 357 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L357)

<a id="gate-84d2b0dd70236d4b"></a> `SmemAlignment` 必须等于 `static_cast<int>(max(CollectiveOp::SmemAlignmentA, CollectiveOp::SmemAlignmentB))`。 [cutlass@e8ecfad7 第 504 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L504)

<a id="gate-46a210f9df87e660"></a> `SmemAlignment` 必须等于 `static_cast<int>(max(CollectiveOp::SmemAlignmentA, CollectiveOp::SmemAlignmentB))`。 [cutlass@f3fde583 第 497 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L497)

<a id="gate-9ba6d7cfeb51982e"></a> `SmemAlignment` 必须等于 `static_cast<int>(max(CollectiveOp::SmemAlignmentA, CollectiveOp::SmemAlignmentB))`。 [cutlass@71275920 第 504 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L504)

<a id="gate-cc0d0a9ab8e1da96"></a> `SmemAlignment` 必须等于 `static_cast<int>(max(CollectiveOp::SmemAlignmentA, CollectiveOp::SmemAlignmentB))`。 [cutlass@df18f5e4 第 493 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L493)

<a id="gate-78d67777c3986035"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@e8ecfad7 第 1091 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1091)

<a id="gate-c20398fff98c5f7d"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@f3fde583 第 1084 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1084)

<a id="gate-a14994f20db1a149"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@71275920 第 1091 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1091)

<a id="gate-6a95bb63f65f2f9e"></a> 以下任选一项：（`ElementPairA_>::value ^ cute::is_tuple<ElementPairB_` 必须满足元组类型条件）；（同时满足：（`NeitherIsTuple` 必须为真）；（`sizeof_bits<ElementA>::value` 必须不同于 `sizeof_bits<ElementB>::value`））。 [cute-gemm@37f3a01e 第 398 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L398)

<a id="gate-b593539866371a67"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 194 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L194)

<a id="gate-63932283ba10b5c0"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 298 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L298)

<a id="gate-13710a2e79d3a6a1"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 419 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L419)

<a id="gate-90ac9d506b22b3c2"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 528 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L528)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
