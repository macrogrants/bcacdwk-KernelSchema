# SM100 collective · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_blockwise_umma_builder · `CollectiveBuilder`

<a id="gate-6b64309c04b4740f"></a> `size<1>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityN`。 [hpc-ops@383b07ad 第 390 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L390)

<a id="gate-e3049990dfa248eb"></a> `size<1>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@f3fde583 第 383 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L383)

<a id="gate-caf069abf5bcb17a"></a> `size<1>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@147f5673 第 388 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L388)

<a id="gate-fb1bf2e238162d65"></a> `size<1>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@71275920 第 388 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L388)

<a id="gate-38fa95f2fc9baea3"></a> `size<1>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@df18f5e4 第 261 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L261)

<a id="gate-cf495a21036af1d6"></a> `size<2>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@e8ecfad7 第 390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L390)

<a id="gate-bcf082ceab295215"></a> `size<2>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityK`。 [hpc-ops@383b07ad 第 391 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L391)

<a id="gate-ec394e2eae260383"></a> `size<2>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@f3fde583 第 384 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L384)

<a id="gate-eb78bd29cf7e1e46"></a> `size<2>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@147f5673 第 389 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L389)

<a id="gate-edc3376a1bb77a81"></a> `size<2>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@71275920 第 389 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L389)

<a id="gate-f4ccba2c1de1cb47"></a> `size<2>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@df18f5e4 第 262 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L262)

## sm100_common · `::sm100_cluster_shape_to_im2col_tma_atom_A`

<a id="gate-04f0ce723057c219"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 66 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L66)

<a id="gate-95063801f34b6f1c"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [hpc-ops@383b07ad 第 66 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L66)

<a id="gate-190b78a068a7e98b"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 66 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L66)

<a id="gate-33aaef971b5b5586"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L71)

<a id="gate-631e7510d7478e01"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [hpc-ops@383b07ad 第 71 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L71)

<a id="gate-80ed022b9b5eeb49"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L71)

<a id="gate-d6626c642c853e59"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L94)

<a id="gate-800d480655a57a3d"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 94 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L94)

<a id="gate-48c03c542e7f1421"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L94)

## sm100_common · `::sm100_cluster_shape_to_im2col_tma_atom_B`

<a id="gate-cbe99d30dbf5a520"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L102)

<a id="gate-81e448f683226b7d"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [hpc-ops@383b07ad 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L102)

<a id="gate-e61ee87d4c9e594a"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L102)

<a id="gate-f8772a45dcb1e7ed"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L107)

<a id="gate-959af7819b312deb"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [hpc-ops@383b07ad 第 107 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L107)

<a id="gate-5c5711e158696960"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L107)

<a id="gate-c2aac941394d51c8"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L129)

<a id="gate-6176e443cc001366"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L129)

<a id="gate-8f3e6455cbdb5506"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L129)

## sm100_common · `::sm100_cluster_shape_to_tma_atom_A`

<a id="gate-f27a3ce7f0839e4b"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L200)

<a id="gate-fd6ba80004d9afeb"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [hpc-ops@383b07ad 第 200 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L200)

<a id="gate-4e11eb146e83d830"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L200)

<a id="gate-c380c6961f6ab22d"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@147f5673 第 200 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L200)

<a id="gate-07eb0d52f8afee68"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@b46b16d0 第 200 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L200)

<a id="gate-9553fb82a4d2ec0b"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@df18f5e4 第 209 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L209)

<a id="gate-acdddc0e783421cc"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L205)

<a id="gate-2be59d8073a6ab97"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [hpc-ops@383b07ad 第 205 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L205)

<a id="gate-113c0222bd6aa0b3"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L205)

<a id="gate-d6a0484f5162788c"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@147f5673 第 205 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L205)

<a id="gate-283d1603ac61fe3d"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@b46b16d0 第 205 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L205)

<a id="gate-63c8809c0a325678"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@df18f5e4 第 214 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L214)

<a id="gate-9d6675e93cc0ad5a"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L228)

<a id="gate-df8cf11e5e0d34f0"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 228 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L228)

<a id="gate-5d670bc05888de93"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L228)

<a id="gate-534d8e0fd2c257aa"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 228 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L228)

<a id="gate-3cfca8e32f51d123"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 228 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L228)

<a id="gate-0dc376ab2ac1709f"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 237 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L237)

## sm100_common · `::sm100_cluster_shape_to_tma_atom_B`

<a id="gate-db379bd88479b479"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L236)

<a id="gate-2f3a3744da25f8a4"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [hpc-ops@383b07ad 第 236 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L236)

<a id="gate-10604155853f2826"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L236)

<a id="gate-4a4e0a5eacf4d8e7"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@147f5673 第 236 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L236)

<a id="gate-61c8cf560fff4044"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@b46b16d0 第 236 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L236)

<a id="gate-b387673fbb8a8a02"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@df18f5e4 第 245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L245)

<a id="gate-d9c87775b53f7889"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@e8ecfad7 第 241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L241)

<a id="gate-553f7c52cdc0269d"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [hpc-ops@383b07ad 第 241 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L241)

<a id="gate-b906675d3ca40076"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@f3fde583 第 241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L241)

<a id="gate-8db7c6060e8caae3"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@147f5673 第 241 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L241)

<a id="gate-51332590261989cd"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@b46b16d0 第 241 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L241)

<a id="gate-a42ed9e069d231f3"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，条件分支 (!IsDynamicCluster)` 生效时，`cluster_shape_mnk 的 mode 0 长度` 可被 `2` 整除。 [cutlass@df18f5e4 第 250 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L250)

<a id="gate-f5ea1ca00ccf4066"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L263)

<a id="gate-4155ad00144e167e"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 263 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L263)

<a id="gate-4b3f4959a4a4edf7"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 263 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L263)

<a id="gate-35edd83787796765"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 263 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L263)

<a id="gate-94892f18900b02e2"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 263 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L263)

<a id="gate-2f390b94cfabc8d1"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 272 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L272)

## sm100_common · `::sm100_cluster_shape_to_tma_atom_SFB`

<a id="gate-e61f9dca009ccf8a"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@e8ecfad7 第 272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L272)

<a id="gate-cfcdd043d17176c9"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [hpc-ops@383b07ad 第 272 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L272)

<a id="gate-d21d852f930f6104"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@f3fde583 第 272 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L272)

<a id="gate-92113b98843ec711"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@147f5673 第 272 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L272)

<a id="gate-38c8a4b89073884e"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@b46b16d0 第 272 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L272)

<a id="gate-d4561ed6c577709a"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L289)

<a id="gate-64177d32df630e86"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 289 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L289)

<a id="gate-2abaf7f53012f81d"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 289 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L289)

<a id="gate-3c85368022d82208"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 289 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L289)

<a id="gate-193bef3e76f35a75"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 289 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L289)

## sm100_common · `::sm100_make_1sm_trivial_tiled_mma`

<a id="gate-6440724ae065ecbe"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 309 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L309)

<a id="gate-cab0002394cae996"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 309 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L309)

<a id="gate-452f9278e940420f"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 309 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L309)

<a id="gate-12fd3289c328e794"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 309 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L309)

<a id="gate-28a05d67a0eb13e1"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@b46b16d0 第 309 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L309)

<a id="gate-29aa46c50ccee916"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@df18f5e4 第 306 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L306)

<a id="gate-2667c3839ddfb081"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 313 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L313)

<a id="gate-427bb089d196a511"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 313 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L313)

<a id="gate-ed63b8c7424c4622"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 313 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L313)

<a id="gate-e7d0720ece34f223"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 313 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L313)

<a id="gate-b2dcb43c85af2e98"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@b46b16d0 第 313 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L313)

<a id="gate-01fc3c00fc112fb8"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 310 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L310)

<a id="gate-4deb4bcbac22adb4"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 316 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L316)

<a id="gate-e2fd4c87fd3d49ca"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 322 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L322)

<a id="gate-b62c61bdffe386d4"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 316 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L316)

<a id="gate-81623ae5bbfa05df"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 322 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L322)

<a id="gate-2cab21d24e4c9351"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 316 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L316)

<a id="gate-028b5be6d4f07588"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 322 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L322)

<a id="gate-9e088e56bfb03381"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@147f5673 第 316 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L316)

<a id="gate-6fd7e3bc068f047e"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@147f5673 第 322 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L322)

<a id="gate-03f32616d8295220"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 316 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L316)

<a id="gate-210a313397d3cd66"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 322 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L322)

<a id="gate-9fd754527fb453fa"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@df18f5e4 第 313 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L313)

<a id="gate-3ec59a4a157d2736"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@df18f5e4 第 319 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L319)

<a id="gate-7c46787e03c7949c"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 355 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L355)

<a id="gate-fd4168bc7bd81704"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 357 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L357)

<a id="gate-c52fedac4ad5ca71"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 357 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L357)

<a id="gate-53c2253d2e32c144"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 357 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L357)

<a id="gate-2b3a236714ba16d3"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 357 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L357)

<a id="gate-5eee30d014c131dd"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 354 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L354)

## sm100_common · `::sm100_make_1sm_ts_trivial_tiled_mma`

<a id="gate-fd8bd88708368a85"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L494)

<a id="gate-10bfd38ef0bf3514"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 498 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L498)

<a id="gate-8512b70b762d90d1"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@b46b16d0 第 498 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L498)

<a id="gate-bc45208047137079"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L498)

<a id="gate-c1108b03ef2741ac"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 502 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L502)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
