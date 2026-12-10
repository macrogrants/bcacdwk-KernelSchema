# HOPPER gemm · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-6caca55ee7565a"></a> **`::make_permute_layout`**。条件 `条件分支 (Transpose)，前项的 else 分支，条件分支 (cutlass::layout::is_trivial_permute<Permute>)，前项的 else 分支`。

<a id="type-6caca55ee7565a-7a6beb"></a> 坐标步长 `StrideOrder` 在此特化采用 `typename PermuteTraits<Permute>::StrideOrder`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L96)

<a id="type-cb1ba01a51f171"></a> **`::sm90_make_gated_output_shape`**。

<a id="type-cb1ba01a51f171-158096"></a> `Tiler` 的形状在该实例绑定为 8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L57)

<a id="type-ecd785c6da4eb4"></a> **`::sm90_make_gated_shape`**。

<a id="type-ecd785c6da4eb4-490484"></a> `Tiler` 的形状在该实例绑定为 8×2。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L48)

<a id="type-3374cafe3f7311"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-3374cafe3f7311-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L603)

<a id="type-3374cafe3f7311-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L610)

<a id="type-3374cafe3f7311-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L611)

<a id="type-3374cafe3f7311-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L612)

<a id="type-3374cafe3f7311-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L613)

<a id="type-0d9e6fc39cc6c8"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-0d9e6fc39cc6c8-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L528)

<a id="type-0d9e6fc39cc6c8-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L535)

<a id="type-0d9e6fc39cc6c8-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L536)

<a id="type-0d9e6fc39cc6c8-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L537)

<a id="type-0d9e6fc39cc6c8-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L538)

<a id="type-1ca3d8e5331256"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-1ca3d8e5331256-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L603)

<a id="type-1ca3d8e5331256-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L610)

<a id="type-1ca3d8e5331256-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L611)

<a id="type-1ca3d8e5331256-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L612)

<a id="type-1ca3d8e5331256-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L613)

<a id="type-db6f7beaee25f6"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-db6f7beaee25f6-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L662)

<a id="type-db6f7beaee25f6-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L669)

<a id="type-db6f7beaee25f6-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L670)

<a id="type-db6f7beaee25f6-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L671)

<a id="type-db6f7beaee25f6-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L672)

<a id="type-9e6857c61a2af8"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-9e6857c61a2af8-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L662)

<a id="type-9e6857c61a2af8-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L669)

<a id="type-9e6857c61a2af8-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L670)

<a id="type-9e6857c61a2af8-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L671)

<a id="type-9e6857c61a2af8-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L672)

<a id="type-08837486f69c8c"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-08837486f69c8c-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L662)

<a id="type-08837486f69c8c-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L669)

<a id="type-08837486f69c8c-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L670)

<a id="type-08837486f69c8c-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L671)

<a id="type-08837486f69c8c-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L672)

<a id="type-988d8c754d95c2"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-988d8c754d95c2-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L528)

<a id="type-988d8c754d95c2-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L535)

<a id="type-988d8c754d95c2-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L536)

<a id="type-988d8c754d95c2-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L537)

<a id="type-988d8c754d95c2-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L538)

<a id="type-7e22e0cc4bbe39"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-7e22e0cc4bbe39-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L603)

<a id="type-7e22e0cc4bbe39-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L610)

<a id="type-7e22e0cc4bbe39-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L611)

<a id="type-7e22e0cc4bbe39-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L612)

<a id="type-7e22e0cc4bbe39-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L613)

<a id="type-e2d5bfa5f3d093"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-e2d5bfa5f3d093-fbe059"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L528)

<a id="type-e2d5bfa5f3d093-4a3679"></a> 坐标步长 `StrideA_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L535)

<a id="type-e2d5bfa5f3d093-94d229"></a> 坐标步长 `StrideB_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L536)

<a id="type-e2d5bfa5f3d093-cdafb6"></a> 坐标步长 `StrideC_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L537)

<a id="type-e2d5bfa5f3d093-5e1b78"></a> 坐标步长 `StrideD_verif` 随 `GemmRef::GemmKernel` 的关联类型 `StrideD` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L538)

<a id="type-facde5250846be"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-facde5250846be-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L432)

<a id="type-519775942b178b"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-519775942b178b-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L400)

<a id="type-8295b23eb03727"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8295b23eb03727-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L527)

<a id="type-24d72509fe17b5"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-24d72509fe17b5-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L527)

<a id="type-3464b4c6bc3b87"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3464b4c6bc3b87-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L400)

<a id="type-0835d566a7090d"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-0835d566a7090d-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L464)

<a id="type-ccdfec791fb34e"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-ccdfec791fb34e-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L400)

<a id="type-7454377ef2a364"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-7454377ef2a364-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L527)

<a id="type-c17dc35e4eca0e"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c17dc35e4eca0e-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L432)

<a id="type-e223b920bf4ee6"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e223b920bf4ee6-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L432)

<a id="type-e22afadc538b58"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e22afadc538b58-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L555)

<a id="type-6378d5de64f8fe"></a> **`BwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-6378d5de64f8fe-47aeb7"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `tuple<int, int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L547)

<a id="type-6378d5de64f8fe-88a893"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L552)

<a id="type-6378d5de64f8fe-df12a7"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L553)

<a id="type-6378d5de64f8fe-f9b130"></a> 坐标步长 `StrideV` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L554)

<a id="type-6378d5de64f8fe-8006f4"></a> 坐标步长 `StrideO` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L555)

<a id="type-6378d5de64f8fe-4c52b5"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L556)

<a id="type-6378d5de64f8fe-ba933f"></a> 坐标步长 `StrideDQ` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L559)

<a id="type-6378d5de64f8fe-30d9fc"></a> 坐标步长 `StrideDK` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L560)

<a id="type-6378d5de64f8fe-b58b98"></a> 坐标步长 `StrideDV` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L561)

<a id="type-6378d5de64f8fe-5f73f7"></a> 坐标步长 `StrideDO` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L562)

<a id="type-6378d5de64f8fe-48bf82"></a> 最终 kernel 类型 `KernelCooperative` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L912)

<a id="type-6378d5de64f8fe-cf45fa"></a> 最终 kernel 类型 `KernelPingpong` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L913)

<a id="type-cc77ae81fe9e7c"></a> **`CooperativeConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-cc77ae81fe9e7c-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L102)

<a id="type-cc77ae81fe9e7c-c92cc7"></a> `TileShape` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L104)

<a id="type-55873a1077a2b2"></a> **`CooperativeConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-55873a1077a2b2-fde728"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8FastAccum`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L124)

<a id="type-55873a1077a2b2-5e14fb"></a> `TileShape` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L126)

<a id="type-f35dc95b06dbcd"></a> **`CooperativeConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-f35dc95b06dbcd-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L102)

<a id="type-f35dc95b06dbcd-c92cc7"></a> `TileShape` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L104)

<a id="type-d98c61d5484e63"></a> **`CooperativeConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-d98c61d5484e63-fde728"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8FastAccum`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L124)

<a id="type-d98c61d5484e63-5e14fb"></a> `TileShape` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L126)

<a id="type-a2553d8d6ffd7f"></a> **`CooperativeConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-a2553d8d6ffd7f-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L102)

<a id="type-a2553d8d6ffd7f-c92cc7"></a> `TileShape` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L104)

<a id="type-3fb1e332ccb29f"></a> **`CooperativeConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-3fb1e332ccb29f-fde728"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8FastAccum`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L124)

<a id="type-3fb1e332ccb29f-5e14fb"></a> `TileShape` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L126)

<a id="type-db1c7a0d33172d"></a> **`ExampleRunner`**。

<a id="type-db1c7a0d33172d-eb48c6"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `gemm::kernel::GemmGather< ProblemShape, Mainloop, Epilogue, void, GatherA, GatherB >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L216)

<a id="type-db1c7a0d33172d-84b895"></a> 主循环路径 `MainloopRef` 在此特化采用 `Mainloop`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L252)

<a id="type-db1c7a0d33172d-47eca9"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `MainloopRef` 和 epilogue `EpilogueRef` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L262)

<a id="type-db1c7a0d33172d-ab92cf"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `MainloopOpt` 和 epilogue `EpilogueOpt` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L296)

<a id="type-d58953318bf0da"></a> **`ExampleRunner`**。

<a id="type-d58953318bf0da-eb48c6"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `gemm::kernel::GemmGather< ProblemShape, Mainloop, Epilogue, void, GatherA, GatherB >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L216)

<a id="type-d58953318bf0da-84b895"></a> 主循环路径 `MainloopRef` 在此特化采用 `Mainloop`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L252)

<a id="type-d58953318bf0da-47eca9"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `MainloopRef` 和 epilogue `EpilogueRef` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L262)

<a id="type-d58953318bf0da-ab92cf"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `MainloopOpt` 和 epilogue `EpilogueOpt` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L296)

<a id="type-f8e537e44d58af"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-f8e537e44d58af-38adbe"></a> `MatrixShape` 的形状在该实例绑定为 `Shape<int,int,int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L287)

<a id="type-f8e537e44d58af-237733"></a> 坐标到存储偏移的映射 `LayoutPermute` 在此特化采用 `remove_cvref_t<decltype(make_permute_layout<Permute, Transpose>(make_layout(MatrixShape{}, Stride{})))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L319)

<a id="type-f8e537e44d58af-8f6eeb"></a> 坐标到存储偏移的映射 `LayoutAP` 在此特化采用 `LayoutPermute<PermuteAReal, StrideA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L321)

<a id="type-f8e537e44d58af-b4069b"></a> 坐标到存储偏移的映射 `LayoutBP` 在此特化采用 `LayoutPermute<PermuteBReal, StrideB, true >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L322)

<a id="type-f8e537e44d58af-8d31a4"></a> 坐标到存储偏移的映射 `LayoutCP` 在此特化采用 `LayoutPermute<PermuteCReal, StrideC, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L323)

<a id="type-f8e537e44d58af-8792bb"></a> 坐标到存储偏移的映射 `LayoutDP` 在此特化采用 `LayoutPermute<PermuteDReal, StrideD, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L324)

<a id="type-f8e537e44d58af-79fb7a"></a> `ProblemShapePermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L338)

<a id="type-f8e537e44d58af-855e13"></a> `ShapeAPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L340)

<a id="type-f8e537e44d58af-7d87c0"></a> `ShapeBPermute` 的形状在该实例绑定为 `Shape<ShapeN, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L341)

<a id="type-f8e537e44d58af-47f344"></a> `ShapeCPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L342)

<a id="type-f8e537e44d58af-c3df94"></a> `ShapeDPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L343)

<a id="type-f8e537e44d58af-7020b2"></a> 坐标步长 `StrideAPermute` 在此特化采用 `conditional_t<DoPermuteA, remove_cvref_t<decltype(stride(LayoutAP{}))>, decltype(compute_default_stride(ShapeAPermute{}, StrideA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L355)

<a id="type-f8e537e44d58af-f73907"></a> 坐标步长 `StrideBPermute` 在此特化采用 `conditional_t<DoPermuteB, remove_cvref_t<decltype(stride(LayoutBP{}))>, decltype(compute_default_stride(ShapeBPermute{}, StrideB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L356)

<a id="type-f8e537e44d58af-dbdecc"></a> 坐标步长 `StrideCPermute` 在此特化采用 `conditional_t<DoPermuteC, remove_cvref_t<decltype(stride(LayoutCP{}))>, decltype(compute_default_stride(ShapeCPermute{}, StrideC{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L357)

<a id="type-f8e537e44d58af-f08682"></a> 坐标步长 `StrideDPermute` 在此特化采用 `conditional_t<DoPermuteD, remove_cvref_t<decltype(stride(LayoutDP{}))>, decltype(compute_default_stride(ShapeDPermute{}, StrideD{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L358)

<a id="type-f8e537e44d58af-bdde38"></a> tile 的表示 `TileMPermute` 在此特化采用 `decltype(select_tile_shape(get<0>(TileShape{}), ShapeM{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L364)

<a id="type-f8e537e44d58af-f21e38"></a> tile 的表示 `TileNPermute` 在此特化采用 `decltype(select_tile_shape(get<1>(TileShape{}), ShapeN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L365)

<a id="type-f8e537e44d58af-aa3318"></a> tile 的表示 `TileKPermute` 在此特化采用 `decltype(select_tile_shape(get<2>(TileShape{}), ShapeK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L366)

<a id="type-f8e537e44d58af-f81454"></a> `TileShapePermute` 的形状在该实例绑定为 `Shape<TileMPermute, TileNPermute, TileKPermute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L368)

<a id="type-f8e537e44d58af-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L412)

<a id="type-f8e537e44d58af-c27e22"></a> GEMM kernel 在此以问题形状 `ProblemShapePermute`、主循环 `CollectiveMainloopPermute` 和 epilogue `CollectiveEpiloguePermute` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L418)

<a id="type-8027329dd32a75"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8027329dd32a75-38adbe"></a> `MatrixShape` 的形状在该实例绑定为 `Shape<int,int,int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L287)

<a id="type-8027329dd32a75-237733"></a> 坐标到存储偏移的映射 `LayoutPermute` 在此特化采用 `remove_cvref_t<decltype(make_permute_layout<Permute, Transpose>(make_layout(MatrixShape{}, Stride{})))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L319)

<a id="type-8027329dd32a75-8f6eeb"></a> 坐标到存储偏移的映射 `LayoutAP` 在此特化采用 `LayoutPermute<PermuteAReal, StrideA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L321)

<a id="type-8027329dd32a75-b4069b"></a> 坐标到存储偏移的映射 `LayoutBP` 在此特化采用 `LayoutPermute<PermuteBReal, StrideB, true >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L322)

<a id="type-8027329dd32a75-8d31a4"></a> 坐标到存储偏移的映射 `LayoutCP` 在此特化采用 `LayoutPermute<PermuteCReal, StrideC, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L323)

<a id="type-8027329dd32a75-8792bb"></a> 坐标到存储偏移的映射 `LayoutDP` 在此特化采用 `LayoutPermute<PermuteDReal, StrideD, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L324)

<a id="type-8027329dd32a75-79fb7a"></a> `ProblemShapePermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L338)

<a id="type-8027329dd32a75-855e13"></a> `ShapeAPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L340)

<a id="type-8027329dd32a75-7d87c0"></a> `ShapeBPermute` 的形状在该实例绑定为 `Shape<ShapeN, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L341)

<a id="type-8027329dd32a75-47f344"></a> `ShapeCPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L342)

<a id="type-8027329dd32a75-c3df94"></a> `ShapeDPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L343)

<a id="type-8027329dd32a75-7020b2"></a> 坐标步长 `StrideAPermute` 在此特化采用 `conditional_t<DoPermuteA, remove_cvref_t<decltype(stride(LayoutAP{}))>, decltype(compute_default_stride(ShapeAPermute{}, StrideA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L355)

<a id="type-8027329dd32a75-f73907"></a> 坐标步长 `StrideBPermute` 在此特化采用 `conditional_t<DoPermuteB, remove_cvref_t<decltype(stride(LayoutBP{}))>, decltype(compute_default_stride(ShapeBPermute{}, StrideB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L356)

<a id="type-8027329dd32a75-dbdecc"></a> 坐标步长 `StrideCPermute` 在此特化采用 `conditional_t<DoPermuteC, remove_cvref_t<decltype(stride(LayoutCP{}))>, decltype(compute_default_stride(ShapeCPermute{}, StrideC{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L357)

<a id="type-8027329dd32a75-f08682"></a> 坐标步长 `StrideDPermute` 在此特化采用 `conditional_t<DoPermuteD, remove_cvref_t<decltype(stride(LayoutDP{}))>, decltype(compute_default_stride(ShapeDPermute{}, StrideD{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L358)

<a id="type-8027329dd32a75-bdde38"></a> tile 的表示 `TileMPermute` 在此特化采用 `decltype(select_tile_shape(get<0>(TileShape{}), ShapeM{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L364)

<a id="type-8027329dd32a75-f21e38"></a> tile 的表示 `TileNPermute` 在此特化采用 `decltype(select_tile_shape(get<1>(TileShape{}), ShapeN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L365)

<a id="type-8027329dd32a75-aa3318"></a> tile 的表示 `TileKPermute` 在此特化采用 `decltype(select_tile_shape(get<2>(TileShape{}), ShapeK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L366)

<a id="type-8027329dd32a75-f81454"></a> `TileShapePermute` 的形状在该实例绑定为 `Shape<TileMPermute, TileNPermute, TileKPermute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L368)

<a id="type-8027329dd32a75-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L412)

<a id="type-8027329dd32a75-c27e22"></a> GEMM kernel 在此以问题形状 `ProblemShapePermute`、主循环 `CollectiveMainloopPermute` 和 epilogue `CollectiveEpiloguePermute` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L418)

<a id="type-89d40d8c484e60"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-89d40d8c484e60-38adbe"></a> `MatrixShape` 的形状在该实例绑定为 `Shape<int,int,int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L287)

<a id="type-89d40d8c484e60-237733"></a> 坐标到存储偏移的映射 `LayoutPermute` 在此特化采用 `remove_cvref_t<decltype(make_permute_layout<Permute, Transpose>(make_layout(MatrixShape{}, Stride{})))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L319)

<a id="type-89d40d8c484e60-8f6eeb"></a> 坐标到存储偏移的映射 `LayoutAP` 在此特化采用 `LayoutPermute<PermuteAReal, StrideA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L321)

<a id="type-89d40d8c484e60-b4069b"></a> 坐标到存储偏移的映射 `LayoutBP` 在此特化采用 `LayoutPermute<PermuteBReal, StrideB, true >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L322)

<a id="type-89d40d8c484e60-8d31a4"></a> 坐标到存储偏移的映射 `LayoutCP` 在此特化采用 `LayoutPermute<PermuteCReal, StrideC, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L323)

<a id="type-89d40d8c484e60-8792bb"></a> 坐标到存储偏移的映射 `LayoutDP` 在此特化采用 `LayoutPermute<PermuteDReal, StrideD, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L324)

<a id="type-89d40d8c484e60-79fb7a"></a> `ProblemShapePermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L338)

<a id="type-89d40d8c484e60-855e13"></a> `ShapeAPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L340)

<a id="type-89d40d8c484e60-7d87c0"></a> `ShapeBPermute` 的形状在该实例绑定为 `Shape<ShapeN, ShapeK, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L341)

<a id="type-89d40d8c484e60-47f344"></a> `ShapeCPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L342)

<a id="type-89d40d8c484e60-c3df94"></a> `ShapeDPermute` 的形状在该实例绑定为 `Shape<ShapeM, ShapeN, ShapeL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L343)

<a id="type-89d40d8c484e60-7020b2"></a> 坐标步长 `StrideAPermute` 在此特化采用 `conditional_t<DoPermuteA, remove_cvref_t<decltype(stride(LayoutAP{}))>, decltype(compute_default_stride(ShapeAPermute{}, StrideA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L355)

<a id="type-89d40d8c484e60-f73907"></a> 坐标步长 `StrideBPermute` 在此特化采用 `conditional_t<DoPermuteB, remove_cvref_t<decltype(stride(LayoutBP{}))>, decltype(compute_default_stride(ShapeBPermute{}, StrideB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L356)

<a id="type-89d40d8c484e60-dbdecc"></a> 坐标步长 `StrideCPermute` 在此特化采用 `conditional_t<DoPermuteC, remove_cvref_t<decltype(stride(LayoutCP{}))>, decltype(compute_default_stride(ShapeCPermute{}, StrideC{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L357)

<a id="type-89d40d8c484e60-f08682"></a> 坐标步长 `StrideDPermute` 在此特化采用 `conditional_t<DoPermuteD, remove_cvref_t<decltype(stride(LayoutDP{}))>, decltype(compute_default_stride(ShapeDPermute{}, StrideD{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L358)

<a id="type-89d40d8c484e60-bdde38"></a> tile 的表示 `TileMPermute` 在此特化采用 `decltype(select_tile_shape(get<0>(TileShape{}), ShapeM{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L364)

<a id="type-89d40d8c484e60-f21e38"></a> tile 的表示 `TileNPermute` 在此特化采用 `decltype(select_tile_shape(get<1>(TileShape{}), ShapeN{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L365)

<a id="type-89d40d8c484e60-aa3318"></a> tile 的表示 `TileKPermute` 在此特化采用 `decltype(select_tile_shape(get<2>(TileShape{}), ShapeK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L366)

<a id="type-89d40d8c484e60-f81454"></a> `TileShapePermute` 的形状在该实例绑定为 `Shape<TileMPermute, TileNPermute, TileKPermute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L368)

<a id="type-89d40d8c484e60-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L412)

<a id="type-89d40d8c484e60-c27e22"></a> GEMM kernel 在此以问题形状 `ProblemShapePermute`、主循环 `CollectiveMainloopPermute` 和 epilogue `CollectiveEpiloguePermute` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L418)

<a id="type-825dfa7c5905c3"></a> **`FmhaBuilder`**。

<a id="type-825dfa7c5905c3-7e1e9f"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `fmha::collective::FmhaMainloopTma<Element, ElementAccumulator, TileShape, Fusion, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L77)

<a id="type-825dfa7c5905c3-1000c1"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `fmha::collective::FmhaFwdEpilogue< Element, ElementAccumulator, typename CollectiveMainloop::TileShapePV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L79)

<a id="type-825dfa7c5905c3-d3a5b7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `fmha::kernel::FmhaKernelTma<CollectiveMainloop, CollectiveEpilogue, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L82)

<a id="type-825dfa7c5905c3-feda57"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `fmha::collective::FmhaMainloopTmaWarpSpecialized< Element, ElementAccumulatorQK, ElementAccumulatorPV, TileShape, LayoutQ, LayoutK, LayoutV, Fusion, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L109)

<a id="type-825dfa7c5905c3-c98929"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `fmha::collective::FmhaFwdEpilogue< Element, ElementAccumulatorPV, typename CollectiveMainloop::TileShapePV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L114)

<a id="type-825dfa7c5905c3-d194a0"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `fmha::kernel::FmhaKernelTmaWarpSpecialized<CollectiveMainloop, CollectiveEpilogue, TileScheduler, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L120)

<a id="type-696e4466a38f92"></a> **`FmhaBwd`**。

<a id="type-696e4466a38f92-cffc37"></a> 主循环路径 `Mainloop` 在此特化采用 `fmha::collective::FmhaBwdMainloopTmaWarpSpecialized< Element, ElementAccumulator, TileShape, fmha::collective::FusionBwdAdapter<Fusion>, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/device/fmha_device_bwd.hpp#L94)

<a id="type-696e4466a38f92-7950c1"></a> 回写路径 `Epilogue` 在此特化采用 `fmha::collective::FmhaBwdEpilogueKV<Element, ElementAccumulator, typename Mainloop::TileShapePV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/device/fmha_device_bwd.hpp#L98)

<a id="type-23b80e4402281d"></a> **`FmhaKernelTmaWarpSpecialized`**。

<a id="type-23b80e4402281d-22f3c6"></a> 主循环路径 `MainloopPipelineOuter` 随 `CollectiveMainloop` 的关联类型 `MainloopPipelineQ` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L64)

<a id="type-23b80e4402281d-401eb3"></a> 主循环路径 `MainloopPipelineInner` 随 `CollectiveMainloop` 的关联类型 `MainloopPipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L65)

<a id="type-23b80e4402281d-8c5952"></a> 主循环路径 `MainloopPipelineReducer` 在此特化采用 `PipelineAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L66)

<a id="type-23b80e4402281d-b1d005"></a> 同步对象 `MathWarpGroupOrderBarrier` 在此特化采用 `OrderedSequenceBarrier< StagesPerMathWarpGroup, NumMmaWarpGroups>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L69)

<a id="type-23b80e4402281d-551c24"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<CollectiveMainloop::kIsPersistent, TensorStorageStruct, TensorStorageUnion>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L80)

<a id="type-5c3f3fbf667c87"></a> **`FmhaKernelTmaWarpSpecialized::SharedStorage`**。

<a id="type-5c3f3fbf667c87-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L93)

<a id="type-f483fa9510146c"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-f483fa9510146c-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L245)

<a id="type-f483fa9510146c-47aeb7"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `tuple<int, int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L248)

<a id="type-f483fa9510146c-7746f2"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L251)

<a id="type-f483fa9510146c-c675ff"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L252)

<a id="type-f483fa9510146c-5170f6"></a> 坐标步长 `StrideV` 在此特化采用 `std::conditional_t<sizeof(Element) == 1, tuple<_1, int, tuple<int, int>>, tuple<int, _1, tuple<int, int>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L253)

<a id="type-f483fa9510146c-06299d"></a> 坐标步长 `StrideO` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L256)

<a id="type-f483fa9510146c-0c77da"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L257)

<a id="type-7472d570cffc49"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 FP8`。

<a id="type-7472d570cffc49-c4f475"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `find_option_t<Tag::kAccQK, float, KernelOptions...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L239)

<a id="type-9082c060a7952a"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 FP8，前项的 else 分支`。

<a id="type-9082c060a7952a-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/88_hopper_fmha.cu#L242)

<a id="type-4564fd7d1148c9"></a> **`GemmGather`**。

<a id="type-4564fd7d1148c9-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L81)

<a id="type-4564fd7d1148c9-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L82)

<a id="type-4564fd7d1148c9-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L91)

<a id="type-4564fd7d1148c9-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L92)

<a id="type-4564fd7d1148c9-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L96)

<a id="type-4564fd7d1148c9-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L99)

<a id="type-c8a0cb0a12a3b5"></a> **`GemmGather`**。

<a id="type-c8a0cb0a12a3b5-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L81)

<a id="type-c8a0cb0a12a3b5-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L82)

<a id="type-c8a0cb0a12a3b5-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L91)

<a id="type-c8a0cb0a12a3b5-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L92)

<a id="type-c8a0cb0a12a3b5-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L96)

<a id="type-c8a0cb0a12a3b5-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L99)

<a id="type-9f7ffb4d1467a7"></a> **`GemmGather`**。

<a id="type-9f7ffb4d1467a7-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L81)

<a id="type-9f7ffb4d1467a7-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L82)

<a id="type-9f7ffb4d1467a7-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L91)

<a id="type-9f7ffb4d1467a7-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L92)

<a id="type-9f7ffb4d1467a7-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L96)

<a id="type-9f7ffb4d1467a7-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L99)

<a id="type-1cd29d49693c5e"></a> **`GemmGather::SharedStorage`**。

<a id="type-1cd29d49693c5e-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L107)

<a id="type-1cd29d49693c5e-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L108)

<a id="type-55b16d34469f38"></a> **`GemmGather::SharedStorage`**。

<a id="type-55b16d34469f38-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L107)

<a id="type-55b16d34469f38-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L108)

<a id="type-994653aed14c2e"></a> **`GemmGather::SharedStorage`**。

<a id="type-994653aed14c2e-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L107)

<a id="type-994653aed14c2e-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L108)

<a id="type-052772adf3b52e"></a> **`GemmGather::SharedStorage::PipelineStorage`**。

<a id="type-052772adf3b52e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L115)

<a id="type-0c907764b5bf6b"></a> **`GemmGather::SharedStorage::PipelineStorage`**。

<a id="type-0c907764b5bf6b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L115)

<a id="type-227ce190ce4f5e"></a> **`GemmGather::SharedStorage::PipelineStorage`**。

<a id="type-227ce190ce4f5e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L115)

<a id="type-2b47637491adbe"></a> **`GemmGivenSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-2b47637491adbe-83024c"></a> GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L143)

<a id="type-2b47637491adbe-0f492d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmGivenSchedule<CooperativeConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L152)

<a id="type-2b47637491adbe-fa7133"></a> 最终 kernel 类型 `GemmKernelPingpong` 在此特化采用 `GemmGivenSchedule<PingpongConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L155)

<a id="type-56e67f34d3e48a"></a> **`GemmGivenSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-56e67f34d3e48a-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L166)

<a id="type-56e67f34d3e48a-0f492d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmGivenSchedule<CooperativeConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L175)

<a id="type-56e67f34d3e48a-fa7133"></a> 最终 kernel 类型 `GemmKernelPingpong` 在此特化采用 `GemmGivenSchedule<PingpongConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L178)

<a id="type-94998c2101a73f"></a> **`GemmGivenSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-94998c2101a73f-83024c"></a> GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L143)

<a id="type-94998c2101a73f-0f492d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmGivenSchedule<CooperativeConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L152)

<a id="type-94998c2101a73f-fa7133"></a> 最终 kernel 类型 `GemmKernelPingpong` 在此特化采用 `GemmGivenSchedule<PingpongConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L155)

<a id="type-4bddd6eab8bc3b"></a> **`GemmGivenSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-4bddd6eab8bc3b-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L166)

<a id="type-4bddd6eab8bc3b-0f492d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmGivenSchedule<CooperativeConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L175)

<a id="type-4bddd6eab8bc3b-fa7133"></a> 最终 kernel 类型 `GemmKernelPingpong` 在此特化采用 `GemmGivenSchedule<PingpongConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L178)

<a id="type-40a9fe1861fa81"></a> **`GemmGivenSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-40a9fe1861fa81-83024c"></a> GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L143)

<a id="type-40a9fe1861fa81-0f492d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmGivenSchedule<CooperativeConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L152)

<a id="type-40a9fe1861fa81-fa7133"></a> 最终 kernel 类型 `GemmKernelPingpong` 在此特化采用 `GemmGivenSchedule<PingpongConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L155)

<a id="type-e72c27dd68de9c"></a> **`GemmGivenSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-e72c27dd68de9c-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L166)

<a id="type-e72c27dd68de9c-0f492d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmGivenSchedule<CooperativeConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L175)

<a id="type-e72c27dd68de9c-fa7133"></a> 最终 kernel 类型 `GemmKernelPingpong` 在此特化采用 `GemmGivenSchedule<PingpongConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L178)

<a id="type-acd15767177e64"></a> **`GettMainloopParams`**。

<a id="type-acd15767177e64-d1f6b3"></a> 缩放表示 `EngineScaleA` 随 `TensorScaleA` 的关联类型 `engine_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L82)

<a id="type-acd15767177e64-3d7725"></a> 缩放表示 `EngineScaleB` 随 `TensorScaleB` 的关联类型 `engine_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L83)

<a id="type-3ec5fd36436e08"></a> **`GettMainloopParams`**。

<a id="type-3ec5fd36436e08-d1f6b3"></a> 缩放表示 `EngineScaleA` 随 `TensorScaleA` 的关联类型 `engine_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L82)

<a id="type-3ec5fd36436e08-3d7725"></a> 缩放表示 `EngineScaleB` 随 `TensorScaleB` 的关联类型 `engine_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L83)

<a id="type-319f0d648fd9d2"></a> **`GroupScaleConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-319f0d648fd9d2-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L135)

<a id="type-319f0d648fd9d2-40fa6d"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum<ScaleGranularityM_, ScaleGranularityN_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L148)

<a id="type-319f0d648fd9d2-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L150)

<a id="type-319f0d648fd9d2-596b54"></a> 缩放表示 `GroupScale1D1DConfig` 在此特化采用 `GroupScaleConfig< 1, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L155)

<a id="type-319f0d648fd9d2-e0187b"></a> 缩放表示 `GroupScale1D2DConfig` 在此特化采用 `GroupScaleConfig< 1, size<1>(TileShape_{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L156)

<a id="type-319f0d648fd9d2-354c7c"></a> 缩放表示 `GroupScale2D1DConfig` 在此特化采用 `GroupScaleConfig<size<0>(TileShape_{}), 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L157)

<a id="type-319f0d648fd9d2-72af06"></a> 缩放表示 `GroupScale2D2DConfig` 在此特化采用 `GroupScaleConfig<size<0>(TileShape_{}), size<1>(TileShape_{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L158)

<a id="type-39fcbeae834cac"></a> **`GroupScaleGemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-39fcbeae834cac-319406"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopWithGroupWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L194)

<a id="type-39fcbeae834cac-a65a0b"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopWithGroupWiseScaling` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L200)

<a id="type-39fcbeae834cac-a233f0"></a> 缩放表示 `GroupScale1D1DGemm` 在此特化采用 `GroupScaleGemm<GroupScale1D1DConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L211)

<a id="type-39fcbeae834cac-fcf184"></a> 缩放表示 `GroupScale1D2DGemm` 在此特化采用 `GroupScaleGemm<GroupScale1D2DConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L212)

<a id="type-39fcbeae834cac-b10e19"></a> 缩放表示 `GroupScale2D1DGemm` 在此特化采用 `GroupScaleGemm<GroupScale2D1DConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L213)

<a id="type-39fcbeae834cac-4082da"></a> 缩放表示 `GroupScale2D2DGemm` 在此特化采用 `GroupScaleGemm<GroupScale2D2DConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L214)

<a id="type-39fcbeae834cac-03e7d4"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L226)

<a id="type-39fcbeae834cac-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L258)

<a id="type-29ed06f5bd9a4c"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213ColumnMajor<D1, D2>>`**。

<a id="type-29ed06f5bd9a4c-314743"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D1>>, Shape<Int<D2>,X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L162)

<a id="type-29ed06f5bd9a4c-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L164)

<a id="type-25fcf313d403c8"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213ColumnMajor<D1, D2>>`**。

<a id="type-25fcf313d403c8-314743"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D1>>, Shape<Int<D2>,X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L162)

<a id="type-25fcf313d403c8-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L164)

<a id="type-86ef0d866f3b9f"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213ColumnMajorInverse<D1, D2>>`**。

<a id="type-86ef0d866f3b9f-72fd4c"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D2>>, Shape<Int<D1>,X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L171)

<a id="type-86ef0d866f3b9f-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L173)

<a id="type-0f73bb2e06cbb3"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213ColumnMajorInverse<D1, D2>>`**。

<a id="type-0f73bb2e06cbb3-72fd4c"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X,Int<D2>>, Shape<Int<D1>,X>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L171)

<a id="type-0f73bb2e06cbb3-7cb98a"></a> 坐标步长 `StrideOrder` 在此特化采用 `inverse_t<IndexOrder>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L173)

<a id="type-a872d6cef70eeb"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213RowMajor<D1, D2>>`**。

<a id="type-a872d6cef70eeb-806d00"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<Int<D1>,X>, Shape<X,Int<D2>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L180)

<a id="type-a872d6cef70eeb-4f63f0"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1,_3>, Step<_0,_2>, Step<_4>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L182)

<a id="type-9bf15daeda0a1c"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213RowMajor<D1, D2>>`**。

<a id="type-9bf15daeda0a1c-806d00"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<Int<D1>,X>, Shape<X,Int<D2>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L180)

<a id="type-9bf15daeda0a1c-4f63f0"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1,_3>, Step<_0,_2>, Step<_4>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L182)

<a id="type-c1211fd5216023"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213RowMajorInverse<D1, D2>>`**。

<a id="type-c1211fd5216023-11eca6"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<Int<D2>,X>, Shape<X,Int<D1>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L189)

<a id="type-c1211fd5216023-4f63f0"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1,_3>, Step<_0,_2>, Step<_4>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L191)

<a id="type-5a73e9a1213e6d"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermute0213RowMajorInverse<D1, D2>>`**。

<a id="type-5a73e9a1213e6d-11eca6"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<Int<D2>,X>, Shape<X,Int<D1>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L189)

<a id="type-5a73e9a1213e6d-4f63f0"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1,_3>, Step<_0,_2>, Step<_4>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L191)

<a id="type-cb087636e7903e"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0213RowMajor<D>>`**。

<a id="type-cb087636e7903e-def8b5"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X>, Shape<X>, Shape<Int<D>,X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L220)

<a id="type-cb087636e7903e-5d2d5a"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_2>, Step<_0>, Step<_1,_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L222)

<a id="type-ce38e4f5f939aa"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0213RowMajor<D>>`**。

<a id="type-ce38e4f5f939aa-def8b5"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X>, Shape<X>, Shape<Int<D>,X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L220)

<a id="type-ce38e4f5f939aa-5d2d5a"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_2>, Step<_0>, Step<_1,_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L222)

<a id="type-aaab4d4e251b50"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0213RowMajorInverse<D>>`**。

<a id="type-aaab4d4e251b50-cd2a6e"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X>, Shape<X,Int<D>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L229)

<a id="type-aaab4d4e251b50-401b41"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1>, Step<_0,_2>, Step<_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L231)

<a id="type-ac81a8210a76e5"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0213RowMajorInverse<D>>`**。

<a id="type-ac81a8210a76e5-cd2a6e"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X>, Shape<X,Int<D>>, Shape<X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L229)

<a id="type-ac81a8210a76e5-401b41"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_1>, Step<_0,_2>, Step<_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L231)

<a id="type-4905dc3b43c57c"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0321ColumnMajor<D>>`**。

<a id="type-4905dc3b43c57c-def8b5"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X>, Shape<X>, Shape<Int<D>,X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L200)

<a id="type-4905dc3b43c57c-c29355"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_0>, Step<_2>, Step<_1,_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L202)

<a id="type-bc08ddc8185c0f"></a> **`PermuteTraits<cutlass::layout::Tensor4DPermuteBMM0321ColumnMajor<D>>`**。

<a id="type-bc08ddc8185c0f-def8b5"></a> `ShapeProfile` 的形状在该实例绑定为 `Shape<Shape<X>, Shape<X>, Shape<Int<D>,X>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L200)

<a id="type-bc08ddc8185c0f-c29355"></a> 坐标步长 `StrideOrder` 在此特化采用 `Step<Step<_0>, Step<_2>, Step<_1,_3>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L202)

[返回HOPPER gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-9d7eab95e)
