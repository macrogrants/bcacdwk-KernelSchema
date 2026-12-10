# SM90 epilogue · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_builder · `::sm90_compute_tile_shape_or_override`

<a id="gate-5657895e2ead1182"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [cute-gemm@37f3a01e 第 134 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L134)

<a id="gate-20e984b4e518de41"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L159)

<a id="gate-e351bfb99ea0d212"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L159)

<a id="gate-bbdeb920c2443f50"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L159)

<a id="gate-8652363cd5d3c00a"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`EpilogueTileType` 必须排除布局类型条件。 [cutlass@df18f5e4 第 158 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L158)

<a id="gate-4bf1737d94913796"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`N` 可被 `16` 整除。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L137)

<a id="gate-57ea7da6b8d0bf3a"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`N` 可被 `16` 整除。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L162)

<a id="gate-0849437c04488d36"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`N` 可被 `16` 整除。 [hpc-ops@383b07ad 第 162 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L162)

<a id="gate-627b9bcb40cc38a7"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`N` 可被 `16` 整除。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L162)

<a id="gate-8ff9219c33a16d20"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)` 生效时，`N` 可被 `16` 整除。 [cutlass@df18f5e4 第 161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L161)

<a id="gate-e737233c48ed372d"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 142 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L142)

<a id="gate-4dc6a90c463c13f9"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L167)

<a id="gate-63c83d86e7a2239a"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 167 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L167)

<a id="gate-52497f3aac88c4ef"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L167)

<a id="gate-07ca617715f97895"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 166 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L166)

<a id="gate-d03ef2686fe64cb7"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，条件分支 (detail::sm90_is_cooperative_v<Schedule>)，前项的 else 分支，条件分支 (detail::sm90_is_warp_specialized_v<Schedule>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 126 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L126)

<a id="gate-2dbb55b269b6e202"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，条件分支 (detail::sm90_is_cooperative_v<Schedule>)，前项的 else 分支，条件分支 (detail::sm90_is_warp_specialized_v<Schedule>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L130)

<a id="gate-f6b9c74c214ce51f"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，条件分支 (detail::sm90_is_cooperative_v<Schedule>)，前项的 else 分支，条件分支 (detail::sm90_is_warp_specialized_v<Schedule>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L130)

<a id="gate-88e06450d9bc9b13"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，条件分支 (detail::sm90_is_cooperative_v<Schedule>)，前项的 else 分支，条件分支 (detail::sm90_is_warp_specialized_v<Schedule>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L130)

<a id="gate-b45ffdf7a92c76c0"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，条件分支 (detail::sm90_is_cooperative_v<Schedule>)，前项的 else 分支，条件分支 (detail::sm90_is_warp_specialized_v<Schedule>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L129)

## sm90_builder · `::sm90_get_epilogue_smem_swizzle_layout_atom`

<a id="gate-0a557580926f5876"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L96)

<a id="gate-b50ce4e9f288e586"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L107)

<a id="gate-831f2606ef7a164e"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 107 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L107)

<a id="gate-1be7b170f85a429c"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L107)

<a id="gate-273a3828e9054975"></a> 当 `条件分支 (cutlass::gemm::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::gemm::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 107 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L107)

## sm90_builder · `CollectiveBuilder`

<a id="gate-232f79ac9a1371b7"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC,ElementCompute>` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 563 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L563)

<a id="gate-63f9ff2c1c2052b1"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC,ElementCompute>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 615 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L615)

<a id="gate-c67e1a55b8b45fc5"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC,ElementCompute>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 615 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L615)

<a id="gate-616ef82eefacb963"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC,ElementCompute>` 必须满足“类型相同”。 [cutlass@f3fde583 第 615 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L615)

<a id="gate-0ac10509c4cf63fa"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC,ElementCompute>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 561 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L561)

<a id="gate-4abdac7e216f7050"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC_,ElementCompute>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 860 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L860)

<a id="gate-41c74164aa90b338"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC_,ElementCompute>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 860 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L860)

<a id="gate-4e5c1507f61338fa"></a> `FusionOperation`、`fusion::LinearCombination<ElementD,ElementCompute,ElementC_,ElementCompute>` 必须满足“类型相同”。 [cutlass@f3fde583 第 860 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L860)

## sm90_builder · `Sm90TmaBuilderImpl`

<a id="gate-38bdf4a15bd0150b"></a> `CopyAtomC`、`void` 必须不满足“类型相同”。 [cutlass@e8ecfad7 第 333 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L333)

<a id="gate-a5c210f69e9ab683"></a> `CopyAtomC`、`void` 必须不满足“类型相同”。 [hpc-ops@383b07ad 第 333 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L333)

<a id="gate-476a0cb02ed24589"></a> `CopyAtomC`、`void` 必须不满足“类型相同”。 [cutlass@f3fde583 第 333 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L333)

## sm90_builder · `UnusedFusionOp`

<a id="gate-d46dca87e52457ca"></a> `CopyAtomC`、`void` 必须不满足“类型相同”。 [cutlass@e8ecfad7 第 795 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L795)

<a id="gate-44a0264c42540941"></a> `CopyAtomC`、`void` 必须不满足“类型相同”。 [hpc-ops@383b07ad 第 795 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L795)

<a id="gate-0421e85fa26a1093"></a> `CopyAtomC`、`void` 必须不满足“类型相同”。 [cutlass@f3fde583 第 795 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L795)

## sm90_epilogue_array_tma_warpspecialized · `::load`

<a id="gate-0ddf7144675287cd"></a> `is_im2col_D` 必须为假。 [cutlass@e8ecfad7 第 515 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L515)

<a id="gate-1ba267a5d6ec7b35"></a> `is_im2col_D` 必须为假。 [hpc-ops@383b07ad 第 517 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L517)

<a id="gate-481db9e53d095dab"></a> `is_im2col_D` 必须为假。 [cutlass@f3fde583 第 517 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L517)

<a id="gate-a9bd8d1656903dc8"></a> `is_im2col_D` 必须为假。 [cutlass@df18f5e4 第 518 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L518)

## sm90_epilogue_array_tma_warpspecialized · `::store`

<a id="gate-f8bf3a74f894ff70"></a> `is_im2col_D` 必须为假。 [cutlass@e8ecfad7 第 694 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L694)

<a id="gate-7f9420b3cf4c989b"></a> `is_im2col_D` 必须为假。 [hpc-ops@383b07ad 第 658 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L658)

<a id="gate-cb32d8f716480fa4"></a> `is_im2col_D` 必须为假。 [cutlass@f3fde583 第 658 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L658)

<a id="gate-cf2b0d074598a952"></a> `is_im2col_D` 必须为假。 [cutlass@df18f5e4 第 665 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L665)

<a id="gate-a20efbf2f312ac7e"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 682 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L682)

<a id="gate-ea609fa1e3b6fa40"></a> `AccEngine` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 646 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L646)

<a id="gate-6f16d47e92a9fae1"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 646 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L646)

<a id="gate-c941ca207449d9a7"></a> `AccEngine` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 653 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L653)

<a id="gate-60133ae5b67c9ed1"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 685 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L685)

<a id="gate-7cdc2acc729008eb"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 649 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L649)

<a id="gate-f4fc4e6d4d9e0897"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 649 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L649)

<a id="gate-2fd9a2989372e584"></a> `TileShapeMNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 656 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L656)

<a id="gate-c286a8a219979610"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@e8ecfad7 第 848 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L848)

<a id="gate-f34c9db2e642e995"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [hpc-ops@383b07ad 第 812 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L812)

<a id="gate-8c9f969ea68bac7b"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@f3fde583 第 812 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L812)

<a id="gate-33aa5403a64b7cce"></a> `! (DelayTmaStore && ReuseSmemC && StagesC` 最大为 `StagesD)`。 [cutlass@df18f5e4 第 806 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L806)

<a id="gate-8c6b9221a06bd405"></a> `rank(AccLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 683 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L683)

<a id="gate-1068e5e43888b18c"></a> `rank(AccLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 647 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L647)

<a id="gate-31a08afb5cb1fcc9"></a> `rank(AccLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 647 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L647)

<a id="gate-9ce1f4102ca4e6fc"></a> `rank(AccLayout{})` 必须等于 `3`。 [cutlass@df18f5e4 第 654 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L654)

<a id="gate-dd69b97152813bad"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 684 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L684)

<a id="gate-1084e725e4b0c051"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 648 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L648)

<a id="gate-2b9303b99c3663ab"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 648 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L648)

<a id="gate-90fde6dd2bae843f"></a> `rank(ProblemShapeMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 655 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L655)

<a id="gate-2e5bccaaf0c688ed"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 687 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L687)

<a id="gate-28ba5936f506d957"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 651 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L651)

<a id="gate-81d4631167cf9223"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@f3fde583 第 651 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L651)

<a id="gate-c4152eb96aeb7fd8"></a> `rank(TileCoordMNKL{})` 必须等于 `4`。 [cutlass@df18f5e4 第 658 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L658)

<a id="gate-07d4304cac231f03"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 686 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L686)

<a id="gate-cf59ae916a48037f"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 650 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L650)

<a id="gate-3cf185da406384d6"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 650 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L650)

<a id="gate-affec94103af3a6b"></a> `rank(TileShapeMNK{})` 必须等于 `3`。 [cutlass@df18f5e4 第 657 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L657)

## sm90_epilogue_array_tma_warpspecialized · `::to_underlying_arguments`

<a id="gate-87f59a25a9ce4b0e"></a> 同时满足：（`is_im2col_C` 必须为假）；（`is_im2col_D` 必须为假）。 [cutlass@e8ecfad7 第 311 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L311)

<a id="gate-c2d7ae0941659ce9"></a> 同时满足：（`is_im2col_C` 必须为假）；（`is_im2col_D` 必须为假）。 [hpc-ops@383b07ad 第 311 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L311)

<a id="gate-d6a75b7960fa4b5e"></a> 同时满足：（`is_im2col_C` 必须为假）；（`is_im2col_D` 必须为假）。 [cutlass@f3fde583 第 311 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L311)

<a id="gate-ad4eb849b0f79d41"></a> 同时满足：（`is_im2col_C` 必须为假）；（`is_im2col_D` 必须为假）。 [cutlass@df18f5e4 第 310 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L310)

## sm90_epilogue_array_tma_warpspecialized · `CollectiveEpilogue`

<a id="gate-adbf6c32b5daec90"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-2669fcd4ebb9d28a"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-ab750845c539f80e"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-173cefce4dddca8d"></a> 同时满足：（`EpilogueTile` 必须排除布局类型条件）；（`EpilogueTile` 必须满足元组类型条件）。 [cutlass@df18f5e4 第 140 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L140)

<a id="gate-3c35648a97dc520f"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L142)

<a id="gate-a7dc0a8ebccdc371"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 142 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L142)

<a id="gate-d341e45387a87d24"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L142)

<a id="gate-2e6f961f40cbcd6c"></a> `rank(CtaTileMNK{})` 必须等于 `3`。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L141)

<a id="gate-76cc7ecfe1041b58"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="gate-df65db08a010bbe8"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 143 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="gate-19205aa122691770"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="gate-7ef929064bcfcbf7"></a> `rank(EpilogueTile{})` 必须等于 `2`。 [cutlass@df18f5e4 第 142 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L142)

<a id="gate-7c39d445040ca99a"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L146)

<a id="gate-a5a1b9cf921adca0"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 146 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L146)

<a id="gate-b562faeb655b04cd"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L146)

<a id="gate-b9434eb9ffc1c21b"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L145)

<a id="gate-f09504bc33e3f573"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L147)

<a id="gate-017049db4fe1e540"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 147 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L147)

<a id="gate-15fbb3c7be4e6efe"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L147)

<a id="gate-76995c478df7fdbe"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 146 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L146)

<a id="gate-9b95f17fbbb3488c"></a> `NonVoidElementD` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L153)

<a id="gate-4cc0ca8cd7deca66"></a> `NonVoidElementD` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 153 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L153)

<a id="gate-86c5c9731f5e2bf4"></a> `NonVoidElementD` 必须排除void 类型条件。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L153)

<a id="gate-a236ff6b745597e9"></a> `NonVoidElementD` 必须排除void 类型条件。 [cutlass@df18f5e4 第 152 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L152)

<a id="gate-e8b57b1d377bde99"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="gate-0186a5d83631b452"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="gate-4d33b1b0894e56b5"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L144)

<a id="gate-ccf1d25503599583"></a> `size<0>(CtaTileMNK{}) % size<0>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L143)

<a id="gate-d7525fdd6c676d69"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L145)

<a id="gate-13dd0353869b8473"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 145 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L145)

<a id="gate-d3f40810f85065cb"></a> `size<1>(CtaTileMNK{}) % size<1>(shape(EpilogueTile{}))` 必须等于 `0`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L145)

[返回SM90 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
