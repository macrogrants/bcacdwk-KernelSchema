# PORTABLE epilogue · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## predicated_tile_iterator · `PredicatedTileIterator`

<a id="gate-cbb9fc421d400878"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 230 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L230)

<a id="gate-e8bae20e384cdc6b"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 215 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L215)

<a id="gate-5481f1c8d4ec79c4"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L231)

<a id="gate-4812dc72c8b91a21"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 231 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L231)

## predicated_tile_iterator_affine · `PredicatedTileIteratorAffineRankN`

<a id="gate-5f06f819df90a260"></a> `Layout::kRank` 可被 `2` 整除。 [cute-gemm@37f3a01e 第 102 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L102)

<a id="gate-e1a44bd862242a4b"></a> `Layout::kRank` 可被 `2` 整除。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L102)

<a id="gate-ec2359f2ae1f45a3"></a> `Layout::kRank` 可被 `2` 整除。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L102)

<a id="gate-0d638486017aa3a6"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cute-gemm@37f3a01e 第 100 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L100)

<a id="gate-13dc65f9ed42732b"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L100)

<a id="gate-65e1fec06770b9a8"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L100)

<a id="gate-d50f3fe45a1dfbec"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L101)

<a id="gate-0b2a149556b5c62f"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L101)

<a id="gate-a10c36a8b2426a22"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L101)

<a id="gate-35ac9a7d063d5226"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L99)

<a id="gate-53f6426a80ce24ea"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L99)

<a id="gate-58a45af4107da016"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L99)

<a id="gate-49284fda7da0be50"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 98 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L98)

<a id="gate-1fae56f372b50328"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L98)

<a id="gate-c5f23870d1fe5dfe"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L98)

<a id="gate-1d03679104671779"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 280 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L280)

<a id="gate-42faca52df3659a1"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L280)

<a id="gate-93f98ebfff9f3677"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L280)

<a id="gate-5ec97b5fe5c479b3"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 281 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L281)

<a id="gate-c56814184477012e"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L281)

<a id="gate-0182443c78b7556c"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 281 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L281)

## predicated_tile_iterator_blas3 · `PredicatedTileIteratorBlas3`

<a id="gate-b1b5f50fd6322656"></a> 以下任选一项：（`kBlasMode` 必须等于 `BlasMode::kSymmetric`）；（`kBlasMode` 必须等于 `BlasMode::kHermitian`）。 [cute-gemm@37f3a01e 第 197 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L197)

<a id="gate-433a58dcc6a4e795"></a> 以下任选一项：（`kBlasMode` 必须等于 `BlasMode::kSymmetric`）；（`kBlasMode` 必须等于 `BlasMode::kHermitian`）。 [cutlass@e8ecfad7 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L197)

<a id="gate-dd6501d8bc404820"></a> 以下任选一项：（`kBlasMode` 必须等于 `BlasMode::kSymmetric`）；（`kBlasMode` 必须等于 `BlasMode::kHermitian`）。 [cutlass@f3fde583 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L197)

<a id="gate-66db8aff3544c524"></a> `AccessType::kElements` 必须等于 `1`。 [cute-gemm@37f3a01e 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L111)

<a id="gate-9bbdb089792ee27e"></a> `AccessType::kElements` 必须等于 `1`。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L111)

<a id="gate-9ebdbca8ff598e41"></a> `AccessType::kElements` 必须等于 `1`。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L111)

<a id="gate-23fdb7f671d703b3"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cute-gemm@37f3a01e 第 98 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L98)

<a id="gate-17cff88d3c7c7b7a"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L98)

<a id="gate-5e8e37297d5dfe31"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L98)

<a id="gate-8b0cb098017bed39"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L99)

<a id="gate-0d4689f6acdf29c4"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L99)

<a id="gate-8a7ac7a94ee9d77a"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L99)

<a id="gate-cf6160d2f803b8df"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cute-gemm@37f3a01e 第 97 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L97)

<a id="gate-c29f7ed8f74cbdaf"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L97)

<a id="gate-88eeeb8d10539675"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L97)

<a id="gate-b7b23c3fcad3582e"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L96)

<a id="gate-6455115d12441c3c"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L96)

<a id="gate-131f524af1475320"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L96)

## predicated_tile_iterator_conv · `Mask`

<a id="gate-2a46dff2fff7e692"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@e8ecfad7 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L245)

<a id="gate-30c49b69ae69ce64"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@f3fde583 第 245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L245)

<a id="gate-d5ceb310cce06b92"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L243)

<a id="gate-64140b271d95c94a"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 243 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L243)

<a id="gate-e96b19cc994cf555"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L244)

<a id="gate-40aeb671ee208858"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 244 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L244)

## predicated_tile_iterator_conv · `PredicatedTileIteratorConv`

<a id="gate-2dd398576a9c592f"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L111)

<a id="gate-ce02184c97322e10"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L111)

<a id="gate-f4151b9beed4209f"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L112)

<a id="gate-fa6b6d1abfc768eb"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L112)

<a id="gate-cd94906d3b39ed68"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L110)

<a id="gate-1b42ff41dd564879"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L110)

<a id="gate-6c3966f9ea5e0ad6"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L109)

<a id="gate-362124a024c81477"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L109)

## predicated_tile_iterator_direct_conv · `PredicatedTileIteratorDirectConv::set_tile_index`

<a id="gate-f067ee0c049b30fa"></a> `PredicatedTileIteratorDirect2dConvParams::stride 的字节数` 必须等于 `8`。 [cute-gemm@37f3a01e 第 213 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L213)

<a id="gate-fb34a846e0e6a303"></a> `PredicatedTileIteratorDirect2dConvParams::stride 的字节数` 必须等于 `8`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L213)

<a id="gate-5072f138280fa418"></a> `PredicatedTileIteratorDirect2dConvParams::stride 的字节数` 必须等于 `8`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L213)

<a id="gate-a10fdb6afd1ea15e"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 211 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L211)

<a id="gate-4f330a3c60109e74"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L211)

<a id="gate-26702d000f66a6bf"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L211)

<a id="gate-155d37b7c532ca27"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 212 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L212)

<a id="gate-5c960bb4b59d71c8"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L212)

<a id="gate-b7350880be881022"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L212)

## predicated_tile_iterator_predicates · `PredicatedTileIteratorPredicates`

<a id="gate-3e5bb800c7812e96"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cute-gemm@37f3a01e 第 93 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L93)

<a id="gate-1d65a4be0da08657"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L93)

<a id="gate-d1786a804030f56a"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L93)

<a id="gate-09b2fbbad71dd72e"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 94 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L94)

<a id="gate-11dee81f9a7902d0"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L94)

<a id="gate-c18bf1dc4d683d51"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L94)

<a id="gate-5ee7a9819d176123"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cute-gemm@37f3a01e 第 92 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L92)

<a id="gate-99b322395f2c5e08"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L92)

<a id="gate-565d34d4f71f5465"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L92)

<a id="gate-1513b1f0123e8fa6"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 91 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L91)

<a id="gate-70bc9916c50b37cb"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L91)

<a id="gate-5150d92475c52849"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L91)

<a id="gate-2edfdf4ce377dfbd"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cute-gemm@37f3a01e 第 190 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L190)

<a id="gate-f5cb7eb913732803"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L190)

<a id="gate-2d4c2de850ecc370"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@f3fde583 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L190)

<a id="gate-7d139008c63e8276"></a> `lower_extent_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L187)

<a id="gate-c3666c9ed3f5861a"></a> `lower_extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L187)

<a id="gate-3317be2cbeba6024"></a> `lower_extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L187)

<a id="gate-3e4cdf6a2c2794f5"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 189 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L189)

<a id="gate-78a405fe64303842"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L189)

<a id="gate-72ac5a8096249af3"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L189)

<a id="gate-90535e51b4402af5"></a> `upper_extent_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 188 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L188)

<a id="gate-0379526bdfa9b0fc"></a> `upper_extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L188)

<a id="gate-bf1f9d305cf33fb3"></a> `upper_extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L188)

## predicated_tile_iterator_strided_dgrad · `PredicatedTileIteratorStridedDgrad`

<a id="gate-c731d0d7e091a097"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cute-gemm@37f3a01e 第 95 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L95)

<a id="gate-86317fba8dae436c"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@e8ecfad7 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L95)

<a id="gate-9cb9390b1822b1c4"></a> `ThreadMap::Iterations::kCluster` 必须大于 `0`。 [cutlass@f3fde583 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L95)

<a id="gate-fd1252c15ba01e0a"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L96)

<a id="gate-6a833b3c18d14402"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L96)

<a id="gate-afa50eaf336a3473"></a> `ThreadMap::Iterations::kColumn` 必须大于 `0`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L96)

<a id="gate-db006b141fa8892a"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cute-gemm@37f3a01e 第 94 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L94)

<a id="gate-4bea8a86b1fea8ae"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L94)

<a id="gate-23123ca82a4b75ab"></a> `ThreadMap::Iterations::kGroup` 必须大于 `0`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L94)

<a id="gate-a68ff44236031a78"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cute-gemm@37f3a01e 第 93 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L93)

<a id="gate-76ec3aaebec2ac2e"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L93)

<a id="gate-80caf81ea1182ca6"></a> `ThreadMap::Iterations::kRow` 必须大于 `0`。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L93)

## predicated_tile_iterator_strided_dgrad · `PredicatedTileIteratorStridedDgrad::Params`

<a id="gate-51ca3f980790dafb"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cute-gemm@37f3a01e 第 210 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L210)

<a id="gate-97e618aadfc70200"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@e8ecfad7 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L210)

<a id="gate-da191d5e2c9985a2"></a> `PredicatedTileIteratorParams::stride 的字节数` 必须等于 `8`。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L210)

<a id="gate-ef27c73ccd909e26"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 208 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L208)

<a id="gate-0a265f464d737cb2"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L208)

<a id="gate-21e7e1f789831774"></a> `extent_row_ 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L208)

<a id="gate-5ea6b37ca0118032"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cute-gemm@37f3a01e 第 209 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L209)

<a id="gate-a9eb0ac2332126d6"></a> `thread_start_row_ 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L209)

[返回PORTABLE epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
