# HOPPER gemm · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-c9c85dc80ab4d9"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0321ColumnMajorInverse<D>>`**。

<a id="type-c9c85dc80ab4d9-b58136"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D>>, Shape<X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L209)

<a id="type-c9c85dc80ab4d9-9d9474"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_0,_2>, Step<_1>, Step<_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L211)

<a id="type-d259ef53c9a3df"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0321ColumnMajorInverse<D>>`**。

<a id="type-d259ef53c9a3df-b58136"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D>>, Shape<X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L209)

<a id="type-d259ef53c9a3df-9d9474"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_0,_2>, Step<_1>, Step<_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L211)

<a id="type-e095b70157c93f"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute02413ColumnMajor<D1, D2, D3>>`**。

<a id="type-e095b70157c93f-caa1e4"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D1>>, Shape<Int<D2>,Int<D3>,X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L240)

<a id="type-e095b70157c93f-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L242)

<a id="type-b20f3031f46edc"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute02413ColumnMajor<D1, D2, D3>>`**。

<a id="type-b20f3031f46edc-caa1e4"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D1>>, Shape<Int<D2>,Int<D3>,X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L240)

<a id="type-b20f3031f46edc-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L242)

<a id="type-86183cecadc639"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute02413ColumnMajorInverse<D1, D2, D3>>`**。

<a id="type-86183cecadc639-dbc5eb"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D2>>, Shape<X,Int<D1>,Int<D3>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L249)

<a id="type-86183cecadc639-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L251)

<a id="type-b438ff5a254547"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute02413ColumnMajorInverse<D1, D2, D3>>`**。

<a id="type-b438ff5a254547-dbc5eb"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D2>>, Shape<X,Int<D1>,Int<D3>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L249)

<a id="type-b438ff5a254547-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L251)

<a id="type-dee80a16cc3ba7"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute20314RowMajor<D1, D2, D3>>`**。

<a id="type-dee80a16cc3ba7-90356c"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<Int<D1>,X>, Shape<X,Int<D3>,Int<D2>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L260)

<a id="type-dee80a16cc3ba7-f036f2"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1,_3>, Step<_0,_2,_4>, Step<_5>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L262)

<a id="type-746b87616355b9"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute20314RowMajor<D1, D2, D3>>`**。

<a id="type-746b87616355b9-90356c"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<Int<D1>,X>, Shape<X,Int<D3>,Int<D2>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L260)

<a id="type-746b87616355b9-f036f2"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1,_3>, Step<_0,_2,_4>, Step<_5>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L262)

<a id="type-b64d87d6881e5a"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute20314RowMajorInverse<D1, D2, D3>>`**。

<a id="type-b64d87d6881e5a-dbc5eb"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D2>>, Shape<X,Int<D1>,Int<D3>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L269)

<a id="type-b64d87d6881e5a-9f1db4"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_4,_2>, Step<_0,_3,_1>, Step<_5>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L271)

<a id="type-5e8b94e1c26a15"></a> **`PermuteTraits<cutlass::layout::Tensor5DPermute20314RowMajorInverse<D1, D2, D3>>`**。

<a id="type-5e8b94e1c26a15-dbc5eb"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D2>>, Shape<X,Int<D1>,Int<D3>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L269)

<a id="type-5e8b94e1c26a15-9f1db4"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_4,_2>, Step<_0,_3,_1>, Step<_5>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L271)

<a id="type-84424b32589173"></a> **`PersistentTileSchedulerSm90GroupTileShapeDependent::advance_to_next_work`**。

<a id="type-84424b32589173-f2ee7b"></a> tile 的表示 `WorkTileWithCallbackInfo` 在此特化采用 `decltype(callback_before_commit(work_tile))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/tile_scheduler_group.hpp#L86)

<a id="type-654ea795a52ad5"></a> **`PingpongConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-654ea795a52ad5-6d4444"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L109)

<a id="type-654ea795a52ad5-fed7ee"></a> `TileShape` 的形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L111)

<a id="type-7b3f0932fb902e"></a> **`PingpongConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-7b3f0932fb902e-cac9f7"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpongFP8FastAccum`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L131)

<a id="type-7b3f0932fb902e-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L133)

<a id="type-20254fcdd0a000"></a> **`PingpongConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-20254fcdd0a000-6d4444"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L109)

<a id="type-20254fcdd0a000-fed7ee"></a> `TileShape` 的形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L111)

<a id="type-911134b4e65b3f"></a> **`PingpongConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-911134b4e65b3f-cac9f7"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpongFP8FastAccum`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L131)

<a id="type-911134b4e65b3f-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L133)

<a id="type-ca58da393c143e"></a> **`PingpongConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-ca58da393c143e-6d4444"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L109)

<a id="type-ca58da393c143e-fed7ee"></a> `TileShape` 的形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L111)

<a id="type-d1743e403eafbd"></a> **`PingpongConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-d1743e403eafbd-cac9f7"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpongFP8FastAccum`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L131)

<a id="type-d1743e403eafbd-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L133)

<a id="type-7a52f7d2c55e7b"></a> **`Sm90CollectiveBuilderGated`**。

<a id="type-7a52f7d2c55e7b-f07477"></a> tile 几何 `TileShape_MNK` 在此特化采用 `decltype(sm90_make_gated_shape<0>(TileShape_MNK_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L78)

<a id="type-7a52f7d2c55e7b-f37adb"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<gemm::TagToStrideA_t<GmemLayoutA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L80)

<a id="type-7a52f7d2c55e7b-2448dc"></a> 坐标步长 `GatedInternalStrideA` 在此特化采用 `detail::GatedStride<0, InternalStrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L81)

<a id="type-7a52f7d2c55e7b-4e7708"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override<ElementD, EpilogueTileType, EpilogueSchedule, TileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L123)

<a id="type-7a52f7d2c55e7b-d15ac5"></a> tile 几何 `GatedTileShape_MNK` 在此特化采用 `decltype(sm90_make_gated_shape<0>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L127)

<a id="type-7a52f7d2c55e7b-275096"></a> 回写路径 `GatedEpilogueTile_MN` 在此特化采用 `decltype(sm90_make_gated_shape<0>(EpilogueTile_MN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L128)

<a id="type-7a52f7d2c55e7b-fe0802"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<gemm::TagToStrideC_t<GmemLayoutTagC>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L130)

<a id="type-7a52f7d2c55e7b-ab4772"></a> 坐标步长 `GatedInternalStrideC` 在此特化采用 `detail::GatedStride<0, InternalStrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L131)

<a id="type-7a52f7d2c55e7b-86c9fd"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<gemm::TagToStrideC_t<GmemLayoutTagD>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L134)

<a id="type-7a52f7d2c55e7b-62e97c"></a> 坐标步长 `GatedInternalStrideD` 在此特化采用 `detail::GatedStride<0, InternalStrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L135)

<a id="type-7a52f7d2c55e7b-81d2a3"></a> 坐标步长 `InternalStrideDAux` 在此特化采用 `detail::GatedOutputStride<0, InternalStrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L139)

<a id="type-7a52f7d2c55e7b-1c8503"></a> 坐标步长 `StrideDAux` 在此特化采用 `conditional_t<IsPtrArray, InternalStrideDAux *, InternalStrideDAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L140)

[返回HOPPER gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-9d7eab95e)
