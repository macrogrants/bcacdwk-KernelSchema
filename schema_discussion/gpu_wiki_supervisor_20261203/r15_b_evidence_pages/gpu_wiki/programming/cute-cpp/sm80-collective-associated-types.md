# SM80 collective · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bf2d4c56ebb3a1"></a> **`CollectiveInverse::blockwise_diagonal_inversed_16x16_to_32x32`**。

<a id="type-bf2d4c56ebb3a1-2a033a"></a> `TileShape` 的形状在该实例绑定为 16×16×16。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L959)

<a id="type-bf2d4c56ebb3a1-cd46f5"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x16_F32F16F16F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L962)

<a id="type-bf2d4c56ebb3a1-ee5e82"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, TileShape{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L963)

<a id="type-d1fe75bc362eee"></a> **`CollectiveInverse::blockwise_diagonal_inversed_32x32_to_64x64`**。

<a id="type-d1fe75bc362eee-cd46f5"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x16_F32F16F16F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1045)

<a id="type-d1fe75bc362eee-5d665c"></a> 矩阵原子类型 `TiledMMA1` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, Shape<_16, _16, _32>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1046)

<a id="type-d1fe75bc362eee-02bfa7"></a> 矩阵原子类型 `TiledMMA2` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, Shape<_16, _32, _16>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1047)

<a id="type-d8ac0d83c8be8d"></a> **`CollectiveInverse::blockwise_diagonal_inversed_8x8_to_16x16`**。

<a id="type-d8ac0d83c8be8d-5d9a34"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x8_F32F16F16F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L875)

<a id="type-d8ac0d83c8be8d-d22c07"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, Shape<_16, _8, _8>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L876)

<a id="type-0382733c0117de"></a> **`CollectiveInverseTF32`**。

<a id="type-0382733c0117de-605cca"></a> 元素或操作数表示 `ElementView` 在此特化采用 `std::conditional_t<RoundingTF32, Element, float>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L236)

<a id="type-0359214b88e86e"></a> **`CollectiveInverseTF32::blockwise_diagonal_inversed_16x16_to_32x32`**。

<a id="type-0359214b88e86e-2a033a"></a> `TileShape` 的形状在该实例绑定为 16×16×16。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L484)

<a id="type-0359214b88e86e-44ab25"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x8_F32TF32TF32F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L487)

<a id="type-0359214b88e86e-ee5e82"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, TileShape{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L488)

<a id="type-d29c72744376ee"></a> **`CollectiveInverseTF32::blockwise_diagonal_inversed_32x32_to_64x64`**。

<a id="type-d29c72744376ee-44ab25"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x8_F32TF32TF32F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L608)

<a id="type-d29c72744376ee-5d665c"></a> 矩阵原子类型 `TiledMMA1` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, Shape<_16, _16, _32>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L609)

<a id="type-d29c72744376ee-02bfa7"></a> 矩阵原子类型 `TiledMMA2` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, Shape<_16, _32, _16>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L610)

<a id="type-30fd0896c5a2ff"></a> **`CollectiveInverseTF32::blockwise_diagonal_inversed_8x8_to_16x16`**。

<a id="type-30fd0896c5a2ff-44ab25"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x8_F32TF32TF32F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L361)

<a id="type-30fd0896c5a2ff-d22c07"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _1>>{}, Shape<_16, _8, _8>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L362)

<a id="type-347dc22cda6a3b"></a> **`CollectiveMma`**。

<a id="type-347dc22cda6a3b-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L104)

<a id="type-347dc22cda6a3b-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L114)

<a id="type-347dc22cda6a3b-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L117)

<a id="type-338bcde2e2c5fe"></a> **`CollectiveMma`**。

<a id="type-338bcde2e2c5fe-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L112)

<a id="type-338bcde2e2c5fe-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L115)

<a id="type-cdf12596100717"></a> **`CollectiveMma`**。

<a id="type-cdf12596100717-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L96)

<a id="type-cdf12596100717-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L99)

<a id="type-cdf12596100717-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L102)

<a id="type-cdf12596100717-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L113)

<a id="type-cdf12596100717-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L114)

<a id="type-cdf12596100717-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L123)

<a id="type-cdf12596100717-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L126)

<a id="type-19de8baea0128b"></a> **`CollectiveMma`**。

<a id="type-19de8baea0128b-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L96)

<a id="type-19de8baea0128b-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L99)

<a id="type-19de8baea0128b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L102)

<a id="type-19de8baea0128b-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L113)

<a id="type-19de8baea0128b-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L114)

<a id="type-19de8baea0128b-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L123)

<a id="type-19de8baea0128b-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm80_mma_array_multistage.hpp#L126)

<a id="type-70e131b1d038cc"></a> **`CollectiveMma`**。

<a id="type-70e131b1d038cc-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L104)

<a id="type-70e131b1d038cc-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L114)

<a id="type-70e131b1d038cc-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L117)

<a id="type-3b24e44e6f1829"></a> **`CollectiveMma`**。

<a id="type-3b24e44e6f1829-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L105)

<a id="type-3b24e44e6f1829-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L115)

<a id="type-3b24e44e6f1829-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L118)

[返回SM80 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-84a9f99af)
