# SM100 epilogue · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_builder · `::epilogue_tile`

<a id="gate-0b7d5e9dfa88c2b7"></a> 当 `条件分支 (not is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，`EpilogueTileType` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 1523 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1523)

<a id="gate-521866d4cf15a9da"></a> 当 `条件分支 (not is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，`EpilogueTileType` 必须满足元组类型条件。 [hpc-ops@383b07ad 第 1502 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1502)

<a id="gate-3349471171b655af"></a> 当 `条件分支 (not is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，`EpilogueTileType` 必须满足元组类型条件。 [cutlass@f3fde583 第 1474 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1474)

<a id="gate-da4b696f8118ffe3"></a> 当 `条件分支 (not is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，`EpilogueTileType` 必须满足元组类型条件。 [cutlass@147f5673 第 1475 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1475)

<a id="gate-2a60a5cdab7f2bf9"></a> 当 `条件分支 (not is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，`EpilogueTileType` 必须满足元组类型条件。 [cutlass@71275920 第 1475 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1475)

<a id="gate-456d86cd622f8927"></a> 当 `条件分支 (not is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，`EpilogueTileType` 必须满足元组类型条件。 [cutlass@df18f5e4 第 783 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L783)

## sm100_builder · `::sm100_dense_compute_tile_shape_or_override`

<a id="gate-6018bd0636b0201b"></a> 同时满足：（`OpClass`、`arch::OpClassSparseTensorOp` 必须不满足“类型相同”）；（`OpClass`、`arch::OpClassBlockScaledSparseTensorOp` 必须不满足“类型相同”）。 [cutlass@e8ecfad7 第 982 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L982)

<a id="gate-c1d036b2165bff16"></a> 同时满足：（`OpClass`、`arch::OpClassSparseTensorOp` 必须不满足“类型相同”）；（`OpClass`、`arch::OpClassBlockScaledSparseTensorOp` 必须不满足“类型相同”）。 [hpc-ops@383b07ad 第 982 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L982)

<a id="gate-dc9a162e71c47c92"></a> 同时满足：（`OpClass`、`arch::OpClassSparseTensorOp` 必须不满足“类型相同”）；（`OpClass`、`arch::OpClassBlockScaledSparseTensorOp` 必须不满足“类型相同”）。 [cutlass@f3fde583 第 982 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L982)

<a id="gate-9fa22aa9da706eb9"></a> 同时满足：（`OpClass`、`arch::OpClassSparseTensorOp` 必须不满足“类型相同”）；（`OpClass`、`arch::OpClassBlockScaledSparseTensorOp` 必须不满足“类型相同”）。 [cutlass@147f5673 第 982 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L982)

<a id="gate-b7af9dd005e860f6"></a> 同时满足：（`OpClass`、`arch::OpClassSparseTensorOp` 必须不满足“类型相同”）；（`OpClass`、`arch::OpClassBlockScaledSparseTensorOp` 必须不满足“类型相同”）。 [cutlass@71275920 第 982 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L982)

<a id="gate-d553ed1a5ef9a931"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，同时满足：（`CtaN` 最小为 `N_min_C`）；（`CtaN` 最小为 `N_min_D`）。 [cutlass@e8ecfad7 第 1047 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1047)

<a id="gate-01495d84c3526b4e"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，同时满足：（`CtaN` 最小为 `N_min_C`）；（`CtaN` 最小为 `N_min_D`）。 [hpc-ops@383b07ad 第 1047 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1047)

<a id="gate-b25690850b371aa4"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，同时满足：（`CtaN` 最小为 `N_min_C`）；（`CtaN` 最小为 `N_min_D`）。 [cutlass@f3fde583 第 1046 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1046)

<a id="gate-313076269e9ac6a0"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，同时满足：（`CtaN` 最小为 `N_min_C`）；（`CtaN` 最小为 `N_min_D`）。 [cutlass@147f5673 第 1047 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1047)

<a id="gate-493bf60f72d80c5a"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，同时满足：（`CtaN` 最小为 `N_min_C`）；（`CtaN` 最小为 `N_min_D`）。 [cutlass@71275920 第 1047 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1047)

<a id="gate-bb16c7356e1211d7"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，`N` 可被 `8` 整除。 [cutlass@e8ecfad7 第 1063 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1063)

<a id="gate-1f5df51f8f6b575e"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，`N` 可被 `8` 整除。 [hpc-ops@383b07ad 第 1063 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1063)

<a id="gate-20c7f2afc08a18c0"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，`N` 可被 `8` 整除。 [cutlass@f3fde583 第 1062 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1062)

<a id="gate-37d2f5f891d414b9"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，`N` 可被 `8` 整除。 [cutlass@147f5673 第 1063 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1063)

<a id="gate-56a70663b5824ab1"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，`N` 可被 `8` 整除。 [cutlass@71275920 第 1063 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1063)

<a id="gate-1b27e47887ed1645"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，同时满足：（`EpilogueTileType` 必须满足元组类型条件）；（`EpilogueTileType` 必须排除布局类型条件）。 [cutlass@e8ecfad7 第 1057 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1057)

<a id="gate-83d5894c885d285d"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，同时满足：（`EpilogueTileType` 必须满足元组类型条件）；（`EpilogueTileType` 必须排除布局类型条件）。 [hpc-ops@383b07ad 第 1057 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1057)

<a id="gate-dd5f80f278d6cb41"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，同时满足：（`EpilogueTileType` 必须满足元组类型条件）；（`EpilogueTileType` 必须排除布局类型条件）。 [cutlass@f3fde583 第 1056 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1056)

<a id="gate-1c55425d7a025e80"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，同时满足：（`EpilogueTileType` 必须满足元组类型条件）；（`EpilogueTileType` 必须排除布局类型条件）。 [cutlass@147f5673 第 1057 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1057)

<a id="gate-c67354a4e029478a"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，同时满足：（`EpilogueTileType` 必须满足元组类型条件）；（`EpilogueTileType` 必须排除布局类型条件）。 [cutlass@71275920 第 1057 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1057)

## sm100_builder · `::sm100_get_epilogue_smem_swizzle_layout_atom`

<a id="gate-e9ad6e88075e697d"></a> 当 `条件分支 (cutlass::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 95 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L95)

<a id="gate-8722cd551614af2a"></a> 当 `条件分支 (cutlass::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 95 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L95)

<a id="gate-ac0f0c42fb119514"></a> 当 `条件分支 (cutlass::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L95)

<a id="gate-e78d7924f7b76dc2"></a> 当 `条件分支 (cutlass::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 95 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L95)

<a id="gate-61298cec1c973d71"></a> 当 `条件分支 (cutlass::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 95 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L95)

<a id="gate-7186053ec7933064"></a> 当 `条件分支 (cutlass::detail::is_major<0>(GmemStrideType{}))，前项的 else 分支，条件分支 (cutlass::detail::is_major<1>(GmemStrideType{}))，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 97 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L97)

## sm100_builder · `::sm100_get_smem_store_op`

<a id="gate-fbdbff444e641832"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@e8ecfad7 第 723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L723)

<a id="gate-c344437610beb7e2"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [hpc-ops@383b07ad 第 723 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L723)

<a id="gate-452f72bcef4509fa"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@f3fde583 第 723 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L723)

<a id="gate-2e5a4898dadf1582"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@147f5673 第 723 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L723)

<a id="gate-7df01bdccae3cc1f"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@71275920 第 723 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L723)

<a id="gate-5927c0c8a92e1ea2"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@df18f5e4 第 240 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L240)

## sm100_builder · `::sm100_get_tmem_load_op`

<a id="gate-9b81933e285c8abb"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 710 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L710)

<a id="gate-ad8c7ef2a7ea7a23"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 710 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L710)

<a id="gate-4509f062d629faad"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 710 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L710)

<a id="gate-79a014b4b5d4ec20"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 710 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L710)

<a id="gate-143495a94878e891"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 710 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L710)

<a id="gate-a7c546d228cf311a"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 227 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L227)

<a id="gate-28bc1f8a02413115"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@e8ecfad7 第 614 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L614)

<a id="gate-94ecce65428026db"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [hpc-ops@383b07ad 第 614 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L614)

<a id="gate-15fd7289086b3378"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@f3fde583 第 614 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L614)

<a id="gate-cdfd48be8d74ff84"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@147f5673 第 614 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L614)

<a id="gate-b70f1126f81af8b5"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@71275920 第 614 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L614)

<a id="gate-7312197884c11ce2"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@df18f5e4 第 131 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L131)

<a id="gate-202c5fada698554b"></a> 以下任选一项：（`num_dp` 必须等于 `16`）；（`num_dp` 必须等于 `32`）。 [cutlass@e8ecfad7 第 604 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L604)

<a id="gate-9e5191059a507b9b"></a> 以下任选一项：（`num_dp` 必须等于 `16`）；（`num_dp` 必须等于 `32`）。 [hpc-ops@383b07ad 第 604 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L604)

<a id="gate-0011a7a4c851d7c2"></a> 以下任选一项：（`num_dp` 必须等于 `16`）；（`num_dp` 必须等于 `32`）。 [cutlass@f3fde583 第 604 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L604)

<a id="gate-88772354ffb6bb96"></a> 以下任选一项：（`num_dp` 必须等于 `16`）；（`num_dp` 必须等于 `32`）。 [cutlass@147f5673 第 604 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L604)

<a id="gate-7406d3b996621161"></a> 以下任选一项：（`num_dp` 必须等于 `16`）；（`num_dp` 必须等于 `32`）。 [cutlass@71275920 第 604 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L604)

<a id="gate-02a3a1f12c4158bb"></a> 以下任选一项：（`num_dp` 必须等于 `16`）；（`num_dp` 必须等于 `32`）。 [cutlass@df18f5e4 第 121 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L121)

<a id="gate-63764381c0c96dc4"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@e8ecfad7 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L702)

<a id="gate-6f8cb1e429472627"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@e8ecfad7 第 706 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L706)

<a id="gate-391af8685e736687"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)` 生效时，`num_dp` 必须等于 `32`。 [hpc-ops@383b07ad 第 702 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L702)

<a id="gate-9b31a046768f6548"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)` 生效时，`num_dp` 必须等于 `32`。 [hpc-ops@383b07ad 第 706 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L706)

<a id="gate-f478c9d37a704ae7"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@f3fde583 第 702 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L702)

<a id="gate-cfb7be042b5f3476"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@f3fde583 第 706 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L706)

<a id="gate-383a3cc1950cdbda"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@147f5673 第 702 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L702)

<a id="gate-2a16aa6f145d8a10"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@147f5673 第 706 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L706)

<a id="gate-4be071963b453cb4"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@71275920 第 702 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L702)

<a id="gate-2bbb6d55f379a98e"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@71275920 第 706 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L706)

<a id="gate-6d720ef61aab87a3"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L219)

<a id="gate-d4ca09957d7bc54f"></a> 当 `条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 32)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 8)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 16 && sizeof_bits_v<ElementD> == 16)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 64 && sizeof_bits_v<ElementD> == 64)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 6)，前项的 else 分支，条件分支 (sizeof_bits_v<ElementAccumulator> == 32 && sizeof_bits_v<ElementD> == 4)` 生效时，`num_dp` 必须等于 `32`。 [cutlass@df18f5e4 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L223)

## sm100_builder · `::sm100_sparse_compute_tile_shape_or_override`

<a id="gate-73a89ec28bbd7252"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 417 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L417)

<a id="gate-68d2f2a24158372c"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 417 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L417)

<a id="gate-6728480706ad7260"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 417 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L417)

<a id="gate-37e77579051fefd4"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 417 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L417)

<a id="gate-ece57b8817f6c786"></a> 当 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支，条件分支 (cute::is_tuple<EpilogueTileType>::value)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 417 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L417)

## sm100_builder · `CollectiveBuilder`

<a id="gate-e9719da6176cc515"></a> `EpilogueTileType`、`EpilogueTileAuto` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 1717 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1717)

<a id="gate-4fb67a16967d41ee"></a> `EpilogueTileType`、`EpilogueTileAuto` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 1696 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1696)

<a id="gate-d6f88312451e1a5a"></a> `EpilogueTileType`、`EpilogueTileAuto` 必须满足“类型相同”。 [cutlass@f3fde583 第 1662 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1662)

<a id="gate-647082bb59539195"></a> `EpilogueTileType`、`EpilogueTileAuto` 必须满足“类型相同”。 [cutlass@147f5673 第 1663 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1663)

<a id="gate-9ccbe7c4b7e19bf8"></a> `EpilogueTileType`、`EpilogueTileAuto` 必须满足“类型相同”。 [cutlass@71275920 第 1663 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1663)

<a id="gate-bad95636197c92e6"></a> `EpilogueTileType`、`EpilogueTileAuto` 必须满足“类型相同”。 [cutlass@df18f5e4 第 969 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L969)

<a id="gate-93f68632af13b553"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@e8ecfad7 第 1478 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1478)

<a id="gate-bc64b7cabaf43e6d"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [hpc-ops@383b07ad 第 1457 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1457)

<a id="gate-aafb718ddc9b67c4"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@f3fde583 第 1429 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1429)

<a id="gate-f6cc9721cba5eae1"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@147f5673 第 1430 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1430)

<a id="gate-9feeeacbd56c0fe6"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@71275920 第 1430 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1430)

<a id="gate-1cee501600076742"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@df18f5e4 第 739 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L739)

<a id="gate-2f46b70b2d2c0f2b"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@e8ecfad7 第 1494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1494)

<a id="gate-73d239e24b285e47"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [hpc-ops@383b07ad 第 1473 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1473)

<a id="gate-1a0f130aca702b9e"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@f3fde583 第 1445 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1445)

<a id="gate-7982aadee1df66aa"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@147f5673 第 1446 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1446)

<a id="gate-35428d0869680870"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@71275920 第 1446 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1446)

<a id="gate-c08e863ae42b6fd1"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@df18f5e4 第 744 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L744)

## sm100_builder · `Sm100TmaBuilderImpl`

<a id="gate-c59d52c29c983e2f"></a> 以下任选一项：（`Is2SmMma` 必须为假）；（`EpilogueTileType`、`EpilogueTileAuto` 必须不满足“类型相同”）；（`FusionOp::IsPerColScaleSupported` 必须为真）；（`EpiSmemMaxBits_` 必须不同于 `16`）；（`size<1>(CtaTileShape_MNK{})` 最大为 `128`）；（`size<1>(CtaTileShape_MNK{})` 可被 `64` 整除）。 [cutlass@e8ecfad7 第 1220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1220)

<a id="gate-eb3cd54e6a2384f8"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@e8ecfad7 第 1174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1174)

<a id="gate-8cc814d6351d4d35"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [hpc-ops@383b07ad 第 1174 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1174)

<a id="gate-d1d290c6d31a5a1c"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@f3fde583 第 1156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1156)

<a id="gate-2d50e2a309a1247f"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@147f5673 第 1157 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1157)

<a id="gate-38ea6bed4cf08396"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@71275920 第 1157 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1157)

<a id="gate-9a8d42bf92ce9d50"></a> `! (Is2SmMma && size<0>(ClusterShape_MNK{}) % 2` 必须等于 `1)`。 [cutlass@df18f5e4 第 468 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L468)

## sm100_builder · `Sm100TmaBuilderImpl::epilogue_tile`

<a id="gate-4796b50df0f7898b"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)` 生效时，同时满足：（`CtaN` 最小为 `N_min_C`）；（`CtaN` 最小为 `N_min_D`）。 [cutlass@df18f5e4 第 574 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L574)

<a id="gate-cfad6ec1d5b1f09c"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，`N` 可被 `8` 整除。 [cutlass@df18f5e4 第 590 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L590)

<a id="gate-75136a67a5bdd742"></a> 当 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)，前项的 else 分支` 生效时，同时满足：（`EpilogueTileType` 必须满足元组类型条件）；（`EpilogueTileType` 必须排除布局类型条件）。 [cutlass@df18f5e4 第 584 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L584)

## sm100_builder · `Sm100TmaBuilderImpl::register_shuffle_op`

<a id="gate-72ef7c42dc2690e9"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@e8ecfad7 第 1324 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1324)

<a id="gate-298888f2ddbd0a3f"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [hpc-ops@383b07ad 第 1303 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1303)

<a id="gate-e7de01b9b8ed94f4"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@f3fde583 第 1275 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1275)

<a id="gate-17fe01908e4dc712"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@147f5673 第 1276 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1276)

<a id="gate-419be5143b936ecd"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@71275920 第 1276 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1276)

<a id="gate-71e01cda290db35b"></a> 以下任选一项：（`is_m_major` 必须为真）；（`is_n_major` 必须为真）。 [cutlass@df18f5e4 第 666 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L666)

## sm100_epilogue_array_nosmem · `::operator()`

<a id="gate-d865125c89b305b9"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@e8ecfad7 第 646 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L646)

<a id="gate-a7aa15cb716458c5"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [hpc-ops@383b07ad 第 645 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L645)

<a id="gate-0e65b28ad8c149e2"></a> `sizeof_bits_v<ElementD>` 必须不同于 `6`。 [cutlass@f3fde583 第 611 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_nosmem.hpp#L611)

[返回SM100 epilogue 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
