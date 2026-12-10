# SM100 collective · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-78868b37723ee5"></a> **`::mma`**。

<a id="type-78868b37723ee5-cc8108"></a> 缩放表示 `ZeroScaler` 在此特化采用 `integral_constant<uint32_t, 0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L860)

<a id="type-78868b37723ee5-f8db2b"></a> 缩放表示 `Scaler` 在此特化采用 `integral_constant<uint32_t, ScalingFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L861)

<a id="type-8b090510746bbc"></a> **`::select_instr`**。

<a id="type-8b090510746bbc-629ea7"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L360)

<a id="type-8b090510746bbc-21115f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L361)

<a id="type-8841b0161d1234"></a> **`::sm100_make_blockscaled_1sm_trivial_tiled_mma`**。

<a id="type-8841b0161d1234-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L831)

<a id="type-8841b0161d1234-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L839)

<a id="type-8841b0161d1234-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L840)

<a id="type-8841b0161d1234-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L846)

<a id="type-8841b0161d1234-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L847)

<a id="type-403d8bb848cd23"></a> **`::sm100_make_blockscaled_1sm_trivial_tiled_mma`**。

<a id="type-403d8bb848cd23-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L831)

<a id="type-403d8bb848cd23-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L839)

<a id="type-403d8bb848cd23-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L840)

<a id="type-403d8bb848cd23-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L846)

<a id="type-403d8bb848cd23-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L847)

<a id="type-74d99e6cf97721"></a> **`::sm100_make_blockscaled_1sm_trivial_tiled_mma`**。

<a id="type-74d99e6cf97721-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L695)

<a id="type-74d99e6cf97721-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L703)

<a id="type-74d99e6cf97721-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L704)

<a id="type-74d99e6cf97721-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L710)

<a id="type-74d99e6cf97721-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L711)

<a id="type-5b623633a61af1"></a> **`::sm100_make_blockscaled_1sm_trivial_tiled_mma`**。

<a id="type-5b623633a61af1-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L426)

<a id="type-5b623633a61af1-629ea7"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L434)

<a id="type-5b623633a61af1-21115f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L435)

<a id="type-5b623633a61af1-c15cd9"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L441)

<a id="type-5b623633a61af1-8b3126"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L442)

<a id="type-0fc9ca9c235243"></a> **`::sm100_make_blockscaled_1sm_trivial_tiled_mma`**。

<a id="type-0fc9ca9c235243-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L695)

<a id="type-0fc9ca9c235243-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L703)

<a id="type-0fc9ca9c235243-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L704)

<a id="type-0fc9ca9c235243-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L710)

<a id="type-0fc9ca9c235243-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L711)

<a id="type-64cea7bf08294a"></a> **`::sm100_make_blockscaled_1sm_trivial_tiled_mma`**。

<a id="type-64cea7bf08294a-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L826)

<a id="type-64cea7bf08294a-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L834)

<a id="type-64cea7bf08294a-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L835)

<a id="type-64cea7bf08294a-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L841)

<a id="type-64cea7bf08294a-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L842)

<a id="type-67b2da925dd207"></a> **`::sm100_make_blockscaled_2sm_trivial_tiled_mma`**。

<a id="type-67b2da925dd207-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L899)

<a id="type-67b2da925dd207-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L900)

<a id="type-67b2da925dd207-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L905)

<a id="type-67b2da925dd207-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L906)

<a id="type-12ea008c9896cb"></a> **`::sm100_make_blockscaled_2sm_trivial_tiled_mma`**。

<a id="type-12ea008c9896cb-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L899)

<a id="type-12ea008c9896cb-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L900)

<a id="type-12ea008c9896cb-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L905)

<a id="type-12ea008c9896cb-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L906)

<a id="type-8ad824a55d2afb"></a> **`::sm100_make_blockscaled_2sm_trivial_tiled_mma`**。

<a id="type-8ad824a55d2afb-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L763)

<a id="type-8ad824a55d2afb-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L764)

<a id="type-8ad824a55d2afb-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L769)

<a id="type-8ad824a55d2afb-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L770)

<a id="type-f90d5abaea7668"></a> **`::sm100_make_blockscaled_2sm_trivial_tiled_mma`**。

<a id="type-f90d5abaea7668-629ea7"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L483)

<a id="type-f90d5abaea7668-21115f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L484)

<a id="type-f90d5abaea7668-c15cd9"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L489)

<a id="type-f90d5abaea7668-8b3126"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L490)

<a id="type-f11049dc6daa85"></a> **`::sm100_make_blockscaled_2sm_trivial_tiled_mma`**。

<a id="type-f11049dc6daa85-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L763)

<a id="type-f11049dc6daa85-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L764)

<a id="type-f11049dc6daa85-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L769)

<a id="type-f11049dc6daa85-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L770)

<a id="type-f557b8b6dcf4f9"></a> **`::sm100_make_blockscaled_2sm_trivial_tiled_mma`**。

<a id="type-f557b8b6dcf4f9-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L894)

<a id="type-f557b8b6dcf4f9-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L895)

<a id="type-f557b8b6dcf4f9-7361e8"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L900)

<a id="type-f557b8b6dcf4f9-693c17"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L901)

<a id="type-7d4134ed2713e8"></a> **`::sm100_make_simt_gmem_tiled_copy_SFA`**。条件 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。

<a id="type-7d4134ed2713e8-953729"></a> 拷贝操作或分片 `ScaleCopyTypeA` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L129)

<a id="type-3b33001d8be604"></a> **`::sm100_make_simt_gmem_tiled_copy_SFA`**。条件 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。

<a id="type-3b33001d8be604-953729"></a> 拷贝操作或分片 `ScaleCopyTypeA` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L131)

<a id="type-77fc5b88230573"></a> **`::sm100_make_simt_gmem_tiled_copy_SFA`**。条件 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。

<a id="type-77fc5b88230573-953729"></a> 拷贝操作或分片 `ScaleCopyTypeA` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L129)

<a id="type-3da0f503f6fac7"></a> **`::sm100_make_simt_gmem_tiled_copy_SFA`**。条件 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。

<a id="type-3da0f503f6fac7-953729"></a> 拷贝操作或分片 `ScaleCopyTypeA` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L129)

<a id="type-1b1d6674c14660"></a> **`::sm100_make_simt_gmem_tiled_copy_SFA`**。条件 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。

<a id="type-1b1d6674c14660-953729"></a> 拷贝操作或分片 `ScaleCopyTypeA` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L131)

<a id="type-30b9fa0b4c3b67"></a> **`::sm100_make_simt_gmem_tiled_copy_SFB`**。条件 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。

<a id="type-30b9fa0b4c3b67-40e642"></a> 拷贝操作或分片 `ScaleCopyTypeB` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L163)

<a id="type-c0f6cb2393dad2"></a> **`::sm100_make_simt_gmem_tiled_copy_SFB`**。条件 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。

<a id="type-c0f6cb2393dad2-40e642"></a> 拷贝操作或分片 `ScaleCopyTypeB` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L165)

<a id="type-ff26b04d821b51"></a> **`::sm100_make_simt_gmem_tiled_copy_SFB`**。条件 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。

<a id="type-ff26b04d821b51-40e642"></a> 拷贝操作或分片 `ScaleCopyTypeB` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L163)

<a id="type-cb91a74b1e4a48"></a> **`::sm100_make_simt_gmem_tiled_copy_SFB`**。条件 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。

<a id="type-cb91a74b1e4a48-40e642"></a> 拷贝操作或分片 `ScaleCopyTypeB` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L163)

<a id="type-f831c488aabd97"></a> **`::sm100_make_simt_gmem_tiled_copy_SFB`**。条件 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。

<a id="type-f831c488aabd97-40e642"></a> 拷贝操作或分片 `ScaleCopyTypeB` 在此特化采用 `uint_byte_t<Alignment>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L165)

<a id="type-5ea160ff9883df"></a> **`::sm100_make_trivial_fastFP32_tiled_mma`**。条件 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )`。

<a id="type-5ea160ff9883df-2784b3"></a> 坐标到存储偏移的映射 `AtomLayout_MNK` 在此特化采用 `decltype(make_layout(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L588)

<a id="type-ed8a597ff46c6d"></a> **`::sm100_make_trivial_fastFP32_tiled_mma`**。条件 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )`。

<a id="type-ed8a597ff46c6d-2784b3"></a> 坐标到存储偏移的映射 `AtomLayout_MNK` 在此特化采用 `decltype(make_layout(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L588)

<a id="type-f658b77a3afe4b"></a> **`::sm100_make_trivial_fastFP32_tiled_mma`**。条件 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )`。

<a id="type-f658b77a3afe4b-2784b3"></a> 坐标到存储偏移的映射 `AtomLayout_MNK` 在此特化采用 `decltype(make_layout(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L498)

<a id="type-16d0ae40fbe330"></a> **`::sm100_make_trivial_fastFP32_tiled_mma`**。条件 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )`。

<a id="type-16d0ae40fbe330-2784b3"></a> 坐标到存储偏移的映射 `AtomLayout_MNK` 在此特化采用 `decltype(make_layout(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L498)

<a id="type-18623dc9f36d5c"></a> **`::sm100_make_trivial_fastFP32_tiled_mma`**。条件 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )`。

<a id="type-18623dc9f36d5c-2784b3"></a> 坐标到存储偏移的映射 `AtomLayout_MNK` 在此特化采用 `decltype(make_layout(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L584)

<a id="type-437bebb4b6da65"></a> **`::sm100_make_trivial_fastFP32_tiled_mma`**。条件 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType> )`。

<a id="type-437bebb4b6da65-2784b3"></a> 坐标到存储偏移的映射 `AtomLayout_MNK` 在此特化采用 `decltype(make_layout(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L495)

<a id="type-7829bf357cf57c"></a> **`CollectiveBuilder`**。

<a id="type-7829bf357cf57c-6950df"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L278)

<a id="type-7829bf357cf57c-fdc8fb"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L279)

<a id="type-7829bf357cf57c-0207dd"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L280)

<a id="type-7829bf357cf57c-1be023"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L281)

<a id="type-7829bf357cf57c-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L294)

<a id="type-7829bf357cf57c-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L295)

<a id="type-7829bf357cf57c-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L312)

<a id="type-7829bf357cf57c-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L313)

<a id="type-7829bf357cf57c-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L317)

<a id="type-7829bf357cf57c-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L318)

<a id="type-7829bf357cf57c-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L321)

<a id="type-7829bf357cf57c-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L324)

<a id="type-7829bf357cf57c-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L327)

<a id="type-7829bf357cf57c-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L328)

<a id="type-7829bf357cf57c-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L329)

<a id="type-7829bf357cf57c-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L330)

<a id="type-7829bf357cf57c-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L334)

<a id="type-7829bf357cf57c-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L335)

<a id="type-7829bf357cf57c-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L336)

<a id="type-7829bf357cf57c-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L338)

<a id="type-7829bf357cf57c-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L340)

<a id="type-7829bf357cf57c-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L343)

<a id="type-7829bf357cf57c-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L345)

<a id="type-7829bf357cf57c-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L357)

<a id="type-7829bf357cf57c-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L374)

<a id="type-7829bf357cf57c-3b4291"></a> 主循环路径 `MainloopABPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L375)

<a id="type-7829bf357cf57c-7c620e"></a> 主循环路径 `MainloopSFPipelineStorage` 在此特化采用 `typename PipelineAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L376)

<a id="type-7829bf357cf57c-5befda"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFA< ElementAccumulator, remove_pointer_t<GmemLayoutSFATag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L386)

<a id="type-7829bf357cf57c-b62a46"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFB< ElementAccumulator, remove_pointer_t<GmemLayoutSFBTag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L390)

<a id="type-7829bf357cf57c-2010af"></a> `BlockTileScale_M` 的编译期表示在该实例绑定为 `Int<size<0>(TileShape_MNK{}) / ScaleGranularityM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L395)

<a id="type-7829bf357cf57c-ae1e2d"></a> `BlockTileScale_N` 的编译期表示在该实例绑定为 `Int<size<1>(TileShape_MNK{}) / ScaleGranularityN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L396)

<a id="type-7829bf357cf57c-813f03"></a> `BlockTileScale_K` 的编译期表示在该实例绑定为 `Int<size<2>(TileShape_MNK{}) / ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L397)

<a id="type-7829bf357cf57c-8620e0"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<BlockTileScale_M, BlockTileScale_N, BlockTileScale_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L399)

<a id="type-c2274adba8cc36"></a> **`CollectiveBuilder`**。

<a id="type-c2274adba8cc36-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L204)

<a id="type-c2274adba8cc36-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L205)

<a id="type-c2274adba8cc36-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L223)

<a id="type-c2274adba8cc36-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L224)

<a id="type-c2274adba8cc36-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L228)

<a id="type-c2274adba8cc36-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L229)

<a id="type-c2274adba8cc36-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L232)

<a id="type-c2274adba8cc36-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L235)

<a id="type-c2274adba8cc36-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L238)

<a id="type-c2274adba8cc36-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L239)

<a id="type-c2274adba8cc36-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L240)

<a id="type-c2274adba8cc36-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L241)

<a id="type-c2274adba8cc36-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L246)

<a id="type-c2274adba8cc36-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L247)

<a id="type-c2274adba8cc36-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L248)

<a id="type-c2274adba8cc36-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L250)

<a id="type-c2274adba8cc36-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L252)

<a id="type-c2274adba8cc36-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L255)

<a id="type-c2274adba8cc36-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L257)

<a id="type-c2274adba8cc36-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L272)

<a id="type-c2274adba8cc36-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L273)

<a id="type-c2274adba8cc36-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L296)

<a id="type-c2274adba8cc36-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L297)

<a id="type-47a99140c88c69"></a> **`CollectiveBuilder`**。

<a id="type-47a99140c88c69-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L205)

<a id="type-47a99140c88c69-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L206)

<a id="type-47a99140c88c69-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L224)

<a id="type-47a99140c88c69-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L225)

<a id="type-47a99140c88c69-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L229)

<a id="type-47a99140c88c69-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L230)

<a id="type-47a99140c88c69-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L233)

<a id="type-47a99140c88c69-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L236)

<a id="type-47a99140c88c69-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L239)

<a id="type-47a99140c88c69-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L240)

<a id="type-47a99140c88c69-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L241)

<a id="type-47a99140c88c69-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L242)

<a id="type-47a99140c88c69-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L247)

<a id="type-47a99140c88c69-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L248)

<a id="type-47a99140c88c69-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L249)

<a id="type-47a99140c88c69-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L251)

<a id="type-47a99140c88c69-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L253)

<a id="type-47a99140c88c69-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L256)

<a id="type-47a99140c88c69-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L258)

<a id="type-47a99140c88c69-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L273)

<a id="type-47a99140c88c69-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L274)

<a id="type-47a99140c88c69-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L295)

<a id="type-47a99140c88c69-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L296)

<a id="type-5cd29215be59bf"></a> **`CollectiveBuilder`**。

<a id="type-5cd29215be59bf-cbcb41"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L142)

<a id="type-5cd29215be59bf-22d1c1"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L143)

<a id="type-5cd29215be59bf-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L148)

<a id="type-5cd29215be59bf-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L149)

<a id="type-5cd29215be59bf-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L152)

<a id="type-5cd29215be59bf-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L155)

<a id="type-5cd29215be59bf-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L158)

<a id="type-5cd29215be59bf-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L159)

<a id="type-5cd29215be59bf-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L161)

<a id="type-5cd29215be59bf-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L164)

<a id="type-5cd29215be59bf-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L168)

<a id="type-5cd29215be59bf-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L169)

<a id="type-5cd29215be59bf-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L180)

<a id="type-5cd29215be59bf-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L181)

<a id="type-5cd29215be59bf-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L184)

<a id="type-5cd29215be59bf-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L186)

<a id="type-5cd29215be59bf-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L189)

<a id="type-5cd29215be59bf-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L192)

<a id="type-5cd29215be59bf-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L235)

<a id="type-0fce80d3787458"></a> **`CollectiveBuilder`**。

<a id="type-0fce80d3787458-9d58d0"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype( detail::sm100_make_simt_f32_tiled_mma< GmemLayoutATag, AlignmentA, GmemLayoutBTag, AlignmentB, CtaShape_MNK, WarpShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L141)

<a id="type-0fce80d3787458-54a53e"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape< M, K>, Stride<_1, Int<CtaShape_M + SmemAlignmentOffsetA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L157)

<a id="type-0fce80d3787458-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L165)

<a id="type-0fce80d3787458-7d7542"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( detail::make_simt_gmem_tiled_copy< GmemCopyAtomA, ThreadCount, AlignmentA, TagToStrideA_t<GmemLayoutATag>, M, K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L167)

<a id="type-0fce80d3787458-05bbd4"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape< N, K>, Stride<_1, Int<CtaShape_N + SmemAlignmentOffsetB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L172)

<a id="type-0fce80d3787458-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L180)

<a id="type-0fce80d3787458-1279f4"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( detail::make_simt_gmem_tiled_copy< GmemCopyAtomB, ThreadCount, AlignmentB, TagToStrideB_t<GmemLayoutBTag>, N, K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L182)

<a id="type-46c77dad196cb1"></a> **`CollectiveBuilder`**。

<a id="type-46c77dad196cb1-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L84)

<a id="type-46c77dad196cb1-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L85)

<a id="type-46c77dad196cb1-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L87)

<a id="type-46c77dad196cb1-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L88)

<a id="type-46c77dad196cb1-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L98)

<a id="type-46c77dad196cb1-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L101)

<a id="type-46c77dad196cb1-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L107)

<a id="type-46c77dad196cb1-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L113)

<a id="type-46c77dad196cb1-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L114)

<a id="type-46c77dad196cb1-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L115)

<a id="type-46c77dad196cb1-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L118)

<a id="type-46c77dad196cb1-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L124)

<a id="type-46c77dad196cb1-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L125)

<a id="type-46c77dad196cb1-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L126)

<a id="type-46c77dad196cb1-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L148)

<a id="type-46c77dad196cb1-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L149)

<a id="type-623a4f91889bca"></a> **`CollectiveBuilder`**。

<a id="type-623a4f91889bca-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L167)

<a id="type-623a4f91889bca-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L168)

<a id="type-623a4f91889bca-61c158"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L190)

<a id="type-623a4f91889bca-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L191)

<a id="type-623a4f91889bca-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L205)

<a id="type-623a4f91889bca-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L207)

<a id="type-623a4f91889bca-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L208)

<a id="type-623a4f91889bca-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L209)

<a id="type-623a4f91889bca-0042f1"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L214)

<a id="type-623a4f91889bca-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L215)

<a id="type-623a4f91889bca-ad80f3"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L216)

<a id="type-623a4f91889bca-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L219)

<a id="type-623a4f91889bca-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L220)

<a id="type-623a4f91889bca-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L223)

<a id="type-623a4f91889bca-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L226)

<a id="type-623a4f91889bca-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L229)

<a id="type-623a4f91889bca-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L232)

<a id="type-623a4f91889bca-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L235)

<a id="type-623a4f91889bca-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L238)

<a id="type-623a4f91889bca-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L241)

<a id="type-623a4f91889bca-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L242)

<a id="type-623a4f91889bca-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L247)

<a id="type-623a4f91889bca-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L248)

<a id="type-623a4f91889bca-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L249)

<a id="type-623a4f91889bca-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L254)

<a id="type-623a4f91889bca-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L255)

<a id="type-623a4f91889bca-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L260)

<a id="type-623a4f91889bca-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L261)

<a id="type-623a4f91889bca-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L262)

<a id="type-623a4f91889bca-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L264)

<a id="type-623a4f91889bca-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L265)

<a id="type-623a4f91889bca-0353a3"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, Sm1xxBlkScaledConfig::deduce_layoutSFA()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L270)

<a id="type-623a4f91889bca-fc2b3d"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(gemm::TagToStrideB_t<GmemLayoutBTag>{}, Sm1xxBlkScaledConfig::deduce_layoutSFB()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L271)

<a id="type-623a4f91889bca-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L278)

<a id="type-e5b7ce7acd2a5f"></a> **`CollectiveBuilder`**。

<a id="type-e5b7ce7acd2a5f-d0e2fc"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, GmemLayoutATagTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L189)

<a id="type-e5b7ce7acd2a5f-27232a"></a> 全局内存映射 `GmemLayoutScaleTag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, GmemLayoutATagTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L190)

<a id="type-e5b7ce7acd2a5f-048f6d"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L197)

<a id="type-e5b7ce7acd2a5f-99040b"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L198)

<a id="type-e5b7ce7acd2a5f-1e3804"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L208)

<a id="type-e5b7ce7acd2a5f-41e168"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L209)

<a id="type-e5b7ce7acd2a5f-223654"></a> 元素或操作数表示 `ElementMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L214)

<a id="type-e5b7ce7acd2a5f-a63c72"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L217)

<a id="type-e5b7ce7acd2a5f-401ccd"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L218)

<a id="type-e5b7ce7acd2a5f-01839e"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L221)

<a id="type-e5b7ce7acd2a5f-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L227)

<a id="type-e5b7ce7acd2a5f-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L228)

<a id="type-e5b7ce7acd2a5f-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L231)

<a id="type-e5b7ce7acd2a5f-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L234)

<a id="type-e5b7ce7acd2a5f-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L237)

<a id="type-e5b7ce7acd2a5f-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L238)

<a id="type-e5b7ce7acd2a5f-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L240)

<a id="type-e5b7ce7acd2a5f-b8cb2c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_B(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L241)

<a id="type-e5b7ce7acd2a5f-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L244)

<a id="type-e5b7ce7acd2a5f-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L246)

<a id="type-e5b7ce7acd2a5f-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L247)

<a id="type-e5b7ce7acd2a5f-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L257)

<a id="type-e5b7ce7acd2a5f-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L258)

<a id="type-e5b7ce7acd2a5f-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L261)

<a id="type-e5b7ce7acd2a5f-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L263)

<a id="type-e5b7ce7acd2a5f-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L264)

<a id="type-e5b7ce7acd2a5f-b880c0"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `gemm::TagToStrideA_t<GmemLayoutScaleTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L273)

<a id="type-e5b7ce7acd2a5f-61e28d"></a> `VoidShapeScale` 的形状在该实例绑定为 `Shape<Shape<Int<128>, _1>, Shape<Int<64>, _1>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L275)

<a id="type-e5b7ce7acd2a5f-2fdf1c"></a> `VoidStrideScale` 的步幅描述在该实例绑定为 `Stride<Stride<_0,_1>,Stride<_0, _1>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L276)

<a id="type-e5b7ce7acd2a5f-09da20"></a> `VoidLayoutScale` 的坐标映射在该实例绑定为 `Layout<VoidShapeScale, VoidStrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L277)

<a id="type-e5b7ce7acd2a5f-8ea68a"></a> 坐标到存储偏移的映射 `NonVoidLayoutScale` 在此特化采用 `conditional_t< is_void_v<LayoutScale>, VoidLayoutScale, LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L279)

<a id="type-e5b7ce7acd2a5f-fe1dde"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, NonVoidLayoutScale{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L282)

<a id="type-4b1914d4497848"></a> **`CollectiveBuilder`**。

<a id="type-4b1914d4497848-d0e2fc"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, GmemLayoutATagTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L189)

<a id="type-4b1914d4497848-27232a"></a> 全局内存映射 `GmemLayoutScaleTag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, GmemLayoutATagTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L190)

<a id="type-4b1914d4497848-048f6d"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L197)

<a id="type-4b1914d4497848-99040b"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L198)

<a id="type-4b1914d4497848-1e3804"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L208)

<a id="type-4b1914d4497848-41e168"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L209)

<a id="type-4b1914d4497848-223654"></a> 元素或操作数表示 `ElementMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L214)

<a id="type-4b1914d4497848-a63c72"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L217)

<a id="type-4b1914d4497848-401ccd"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L218)

<a id="type-4b1914d4497848-01839e"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L221)

<a id="type-4b1914d4497848-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L227)

<a id="type-4b1914d4497848-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L228)

<a id="type-4b1914d4497848-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L231)

<a id="type-4b1914d4497848-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L234)

<a id="type-4b1914d4497848-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L237)

<a id="type-4b1914d4497848-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L238)

<a id="type-4b1914d4497848-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L240)

<a id="type-4b1914d4497848-b8cb2c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_B(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L241)

<a id="type-4b1914d4497848-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L244)

<a id="type-4b1914d4497848-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L246)

<a id="type-4b1914d4497848-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L247)

<a id="type-4b1914d4497848-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L257)

<a id="type-4b1914d4497848-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L258)

<a id="type-4b1914d4497848-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L261)

<a id="type-4b1914d4497848-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L263)

<a id="type-4b1914d4497848-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L264)

<a id="type-4b1914d4497848-b880c0"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `gemm::TagToStrideA_t<GmemLayoutScaleTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L273)

<a id="type-4b1914d4497848-61e28d"></a> `VoidShapeScale` 的形状在该实例绑定为 `Shape<Shape<Int<128>, _1>, Shape<Int<64>, _1>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L275)

<a id="type-4b1914d4497848-2fdf1c"></a> `VoidStrideScale` 的步幅描述在该实例绑定为 `Stride<Stride<_0,_1>,Stride<_0, _1>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L276)

<a id="type-4b1914d4497848-09da20"></a> `VoidLayoutScale` 的坐标映射在该实例绑定为 `Layout<VoidShapeScale, VoidStrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L277)

<a id="type-4b1914d4497848-8ea68a"></a> 坐标到存储偏移的映射 `NonVoidLayoutScale` 在此特化采用 `conditional_t< is_void_v<LayoutScale>, VoidLayoutScale, LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L279)

<a id="type-4b1914d4497848-fe1dde"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, NonVoidLayoutScale{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L282)

<a id="type-22b311c00760c4"></a> **`CollectiveBuilder`**。

<a id="type-22b311c00760c4-9d58d0"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype( detail::sm100_make_simt_f32_tiled_mma< GmemLayoutATag, AlignmentA, GmemLayoutBTag, AlignmentB, CtaShape_MNK, WarpShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L144)

<a id="type-22b311c00760c4-54a53e"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape< M, K>, Stride<_1, Int<CtaShape_M + SmemAlignmentOffsetA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L160)

<a id="type-22b311c00760c4-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L168)

<a id="type-22b311c00760c4-7d7542"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( detail::make_simt_gmem_tiled_copy< GmemCopyAtomA, ThreadCount, AlignmentA, TagToStrideA_t<GmemLayoutATag>, M, K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L170)

<a id="type-22b311c00760c4-05bbd4"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape< N, K>, Stride<_1, Int<CtaShape_N + SmemAlignmentOffsetB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L175)

<a id="type-22b311c00760c4-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L183)

<a id="type-22b311c00760c4-1279f4"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( detail::make_simt_gmem_tiled_copy< GmemCopyAtomB, ThreadCount, AlignmentB, TagToStrideB_t<GmemLayoutBTag>, N, K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L185)

<a id="type-b8b59720f38633"></a> **`CollectiveBuilder`**。

<a id="type-b8b59720f38633-629ea7"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L618)

<a id="type-b8b59720f38633-21115f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<KernelScheduleType, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L619)

<a id="type-b8b59720f38633-e161b7"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L642)

<a id="type-b8b59720f38633-116230"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L643)

<a id="type-b8b59720f38633-917e99"></a> 缩放表示 `Sm100BlkScaledConfig` 在此特化采用 `detail::Sm100BlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L654)

<a id="type-b8b59720f38633-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L656)

<a id="type-b8b59720f38633-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L657)

<a id="type-b8b59720f38633-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L660)

<a id="type-b8b59720f38633-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L663)

<a id="type-b8b59720f38633-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L666)

<a id="type-b8b59720f38633-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L669)

<a id="type-b8b59720f38633-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L672)

<a id="type-b8b59720f38633-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L675)

<a id="type-b8b59720f38633-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L678)

<a id="type-b8b59720f38633-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L679)

<a id="type-b8b59720f38633-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L684)

<a id="type-b8b59720f38633-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L685)

<a id="type-b8b59720f38633-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L686)

<a id="type-b8b59720f38633-c6512a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm100BlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L694)

<a id="type-b8b59720f38633-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L695)

<a id="type-b8b59720f38633-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L700)

<a id="type-b8b59720f38633-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L701)

<a id="type-b8b59720f38633-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L702)

<a id="type-b8b59720f38633-121219"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm100BlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L704)

<a id="type-b8b59720f38633-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L705)

<a id="type-b8b59720f38633-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L712)

<a id="type-b8b59720f38633-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L713)

<a id="type-b8b59720f38633-f5af96"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm100BlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L714)

<a id="type-b8b59720f38633-344e0e"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm100BlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L715)

<a id="type-b8b59720f38633-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L716)

<a id="type-b8b59720f38633-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L717)

<a id="type-b8b59720f38633-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L718)

<a id="type-b8b59720f38633-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L719)

<a id="type-b8b59720f38633-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L737)

<a id="type-75539ec0961c07"></a> **`CollectiveBuilder`**。

<a id="type-75539ec0961c07-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L84)

<a id="type-75539ec0961c07-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L85)

<a id="type-75539ec0961c07-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L87)

<a id="type-75539ec0961c07-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L88)

<a id="type-75539ec0961c07-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L98)

<a id="type-75539ec0961c07-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L101)

<a id="type-75539ec0961c07-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L107)

<a id="type-75539ec0961c07-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L113)

<a id="type-75539ec0961c07-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L114)

<a id="type-75539ec0961c07-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L115)

<a id="type-75539ec0961c07-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L118)

<a id="type-75539ec0961c07-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L124)

<a id="type-75539ec0961c07-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L125)

<a id="type-75539ec0961c07-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L126)

<a id="type-75539ec0961c07-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L148)

<a id="type-75539ec0961c07-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L149)

<a id="type-80099ec5947f2a"></a> **`CollectiveBuilder`**。

<a id="type-80099ec5947f2a-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L137)

<a id="type-80099ec5947f2a-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L138)

<a id="type-80099ec5947f2a-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L161)

<a id="type-80099ec5947f2a-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L162)

<a id="type-80099ec5947f2a-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L173)

<a id="type-80099ec5947f2a-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L175)

<a id="type-80099ec5947f2a-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L176)

<a id="type-80099ec5947f2a-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L179)

<a id="type-80099ec5947f2a-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L182)

<a id="type-80099ec5947f2a-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L185)

<a id="type-80099ec5947f2a-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L188)

<a id="type-80099ec5947f2a-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L191)

<a id="type-80099ec5947f2a-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L194)

<a id="type-80099ec5947f2a-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L197)

<a id="type-80099ec5947f2a-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L198)

<a id="type-80099ec5947f2a-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L203)

<a id="type-80099ec5947f2a-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L204)

<a id="type-80099ec5947f2a-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L205)

<a id="type-80099ec5947f2a-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L213)

<a id="type-80099ec5947f2a-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L214)

<a id="type-80099ec5947f2a-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L219)

<a id="type-80099ec5947f2a-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L220)

<a id="type-80099ec5947f2a-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L221)

<a id="type-80099ec5947f2a-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L223)

<a id="type-80099ec5947f2a-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L224)

<a id="type-80099ec5947f2a-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L231)

<a id="type-80099ec5947f2a-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L232)

<a id="type-80099ec5947f2a-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L233)

<a id="type-80099ec5947f2a-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L234)

<a id="type-80099ec5947f2a-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L235)

<a id="type-80099ec5947f2a-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L236)

<a id="type-80099ec5947f2a-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L237)

<a id="type-80099ec5947f2a-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L238)

<a id="type-80099ec5947f2a-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L260)

<a id="type-6ba0932b514770"></a> **`CollectiveBuilder`**。

<a id="type-6ba0932b514770-cbcb41"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L160)

<a id="type-6ba0932b514770-22d1c1"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L163)

<a id="type-6ba0932b514770-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L171)

<a id="type-6ba0932b514770-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L172)

<a id="type-6ba0932b514770-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L175)

<a id="type-6ba0932b514770-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L178)

<a id="type-6ba0932b514770-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L181)

<a id="type-6ba0932b514770-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L182)

<a id="type-6ba0932b514770-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L184)

<a id="type-6ba0932b514770-b0c73b"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorACompute, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L187)

<a id="type-6ba0932b514770-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L191)

<a id="type-6ba0932b514770-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L192)

<a id="type-6ba0932b514770-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L203)

<a id="type-6ba0932b514770-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L204)

<a id="type-6ba0932b514770-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L207)

<a id="type-6ba0932b514770-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L209)

<a id="type-6ba0932b514770-42dffc"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorBCompute, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L212)

<a id="type-6ba0932b514770-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L215)

<a id="type-6ba0932b514770-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L266)

<a id="type-c91cba6abc9e4f"></a> **`CollectiveBuilder`**。

<a id="type-c91cba6abc9e4f-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L167)

<a id="type-c91cba6abc9e4f-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L168)

<a id="type-c91cba6abc9e4f-61c158"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L190)

<a id="type-c91cba6abc9e4f-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L191)

<a id="type-c91cba6abc9e4f-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L205)

<a id="type-c91cba6abc9e4f-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L207)

<a id="type-c91cba6abc9e4f-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L208)

<a id="type-c91cba6abc9e4f-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L209)

<a id="type-c91cba6abc9e4f-0042f1"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L214)

<a id="type-c91cba6abc9e4f-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L215)

<a id="type-c91cba6abc9e4f-ad80f3"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L216)

<a id="type-c91cba6abc9e4f-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L219)

<a id="type-c91cba6abc9e4f-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L220)

<a id="type-c91cba6abc9e4f-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L223)

<a id="type-c91cba6abc9e4f-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L226)

<a id="type-c91cba6abc9e4f-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L229)

<a id="type-c91cba6abc9e4f-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L232)

<a id="type-c91cba6abc9e4f-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L235)

<a id="type-c91cba6abc9e4f-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L238)

<a id="type-c91cba6abc9e4f-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L241)

<a id="type-c91cba6abc9e4f-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L242)

<a id="type-c91cba6abc9e4f-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L247)

<a id="type-c91cba6abc9e4f-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L248)

<a id="type-c91cba6abc9e4f-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L249)

<a id="type-c91cba6abc9e4f-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L254)

<a id="type-c91cba6abc9e4f-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L255)

<a id="type-c91cba6abc9e4f-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L260)

<a id="type-c91cba6abc9e4f-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L261)

<a id="type-c91cba6abc9e4f-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L262)

<a id="type-c91cba6abc9e4f-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L264)

<a id="type-c91cba6abc9e4f-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L265)

<a id="type-c91cba6abc9e4f-0353a3"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, Sm1xxBlkScaledConfig::deduce_layoutSFA()))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L270)

<a id="type-c91cba6abc9e4f-fc2b3d"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(gemm::TagToStrideB_t<GmemLayoutBTag>{}, Sm1xxBlkScaledConfig::deduce_layoutSFB()))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L271)

<a id="type-c91cba6abc9e4f-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L278)

<a id="type-341ff6c3872fce"></a> **`CollectiveBuilder`**。

<a id="type-341ff6c3872fce-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L131)

<a id="type-341ff6c3872fce-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L132)

<a id="type-341ff6c3872fce-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L155)

<a id="type-341ff6c3872fce-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L156)

<a id="type-341ff6c3872fce-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L165)

<a id="type-341ff6c3872fce-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L166)

<a id="type-341ff6c3872fce-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L174)

<a id="type-341ff6c3872fce-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L177)

<a id="type-341ff6c3872fce-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L180)

<a id="type-341ff6c3872fce-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L187)

<a id="type-341ff6c3872fce-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L188)

<a id="type-341ff6c3872fce-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L191)

<a id="type-341ff6c3872fce-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L193)

<a id="type-341ff6c3872fce-23c8d2"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof_bits<ElementB>::value) * AlignmentB / 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L196)

<a id="type-341ff6c3872fce-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L202)

<a id="type-341ff6c3872fce-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L203)

<a id="type-341ff6c3872fce-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L204)

<a id="type-341ff6c3872fce-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L207)

<a id="type-341ff6c3872fce-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L209)

<a id="type-341ff6c3872fce-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L212)

<a id="type-341ff6c3872fce-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L213)

<a id="type-341ff6c3872fce-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L215)

<a id="type-341ff6c3872fce-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L216)

<a id="type-341ff6c3872fce-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L217)

<a id="type-341ff6c3872fce-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L218)

<a id="type-341ff6c3872fce-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L223)

<a id="type-341ff6c3872fce-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L224)

<a id="type-341ff6c3872fce-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L225)

<a id="type-341ff6c3872fce-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L226)

<a id="type-341ff6c3872fce-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L227)

<a id="type-341ff6c3872fce-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L228)

<a id="type-341ff6c3872fce-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L229)

<a id="type-341ff6c3872fce-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L230)

<a id="type-341ff6c3872fce-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L258)

<a id="type-1d049b670eaebd"></a> **`CollectiveBuilder`**。

<a id="type-1d049b670eaebd-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L204)

<a id="type-1d049b670eaebd-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L205)

<a id="type-1d049b670eaebd-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L223)

<a id="type-1d049b670eaebd-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L224)

<a id="type-1d049b670eaebd-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L228)

<a id="type-1d049b670eaebd-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L229)

<a id="type-1d049b670eaebd-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L232)

<a id="type-1d049b670eaebd-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L235)

<a id="type-1d049b670eaebd-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L238)

<a id="type-1d049b670eaebd-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L239)

<a id="type-1d049b670eaebd-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L240)

<a id="type-1d049b670eaebd-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L241)

<a id="type-1d049b670eaebd-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L246)

<a id="type-1d049b670eaebd-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L247)

<a id="type-1d049b670eaebd-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L248)

<a id="type-1d049b670eaebd-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L250)

<a id="type-1d049b670eaebd-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L252)

<a id="type-1d049b670eaebd-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L255)

<a id="type-1d049b670eaebd-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L257)

<a id="type-1d049b670eaebd-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L272)

<a id="type-1d049b670eaebd-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L273)

<a id="type-1d049b670eaebd-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L296)

<a id="type-1d049b670eaebd-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L297)

<a id="type-cd15c0ec205e32"></a> **`CollectiveBuilder`**。

<a id="type-cd15c0ec205e32-cbcb41"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L144)

<a id="type-cd15c0ec205e32-22d1c1"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L145)

<a id="type-cd15c0ec205e32-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L150)

<a id="type-cd15c0ec205e32-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L151)

<a id="type-cd15c0ec205e32-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L154)

<a id="type-cd15c0ec205e32-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L157)

<a id="type-cd15c0ec205e32-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L160)

<a id="type-cd15c0ec205e32-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L161)

<a id="type-cd15c0ec205e32-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L163)

<a id="type-cd15c0ec205e32-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L166)

<a id="type-cd15c0ec205e32-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L170)

<a id="type-cd15c0ec205e32-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L171)

<a id="type-cd15c0ec205e32-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L182)

<a id="type-cd15c0ec205e32-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L183)

<a id="type-cd15c0ec205e32-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L186)

<a id="type-cd15c0ec205e32-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L188)

<a id="type-cd15c0ec205e32-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L191)

<a id="type-cd15c0ec205e32-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L194)

<a id="type-cd15c0ec205e32-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L237)

<a id="type-604d10678713a0"></a> **`CollectiveBuilder`**。

<a id="type-604d10678713a0-9d58d0"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype( detail::sm100_make_simt_f32_tiled_mma< GmemLayoutATag, AlignmentA, GmemLayoutBTag, AlignmentB, CtaShape_MNK, WarpShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L144)

<a id="type-604d10678713a0-54a53e"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape< M, K>, Stride<_1, Int<CtaShape_M + SmemAlignmentOffsetA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L160)

<a id="type-604d10678713a0-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L168)

<a id="type-604d10678713a0-7d7542"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( detail::make_simt_gmem_tiled_copy< GmemCopyAtomA, ThreadCount, AlignmentA, TagToStrideA_t<GmemLayoutATag>, M, K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L170)

<a id="type-604d10678713a0-05bbd4"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape< N, K>, Stride<_1, Int<CtaShape_N + SmemAlignmentOffsetB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L175)

<a id="type-604d10678713a0-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L183)

<a id="type-604d10678713a0-1279f4"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( detail::make_simt_gmem_tiled_copy< GmemCopyAtomB, ThreadCount, AlignmentB, TagToStrideB_t<GmemLayoutBTag>, N, K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L185)

<a id="type-4ace17358ead1e"></a> **`CollectiveBuilder`**。

<a id="type-4ace17358ead1e-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L319)

<a id="type-4ace17358ead1e-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L320)

<a id="type-4ace17358ead1e-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L338)

<a id="type-4ace17358ead1e-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L339)

<a id="type-4ace17358ead1e-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L340)

<a id="type-4ace17358ead1e-9a4f3d"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMmaRaw> < 8, uint8_t, ElementAMmaRaw>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L344)

<a id="type-4ace17358ead1e-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L345)

<a id="type-4ace17358ead1e-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L346)

<a id="type-4ace17358ead1e-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L349)

<a id="type-4ace17358ead1e-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L350)

<a id="type-4ace17358ead1e-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L353)

<a id="type-4ace17358ead1e-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L356)

<a id="type-4ace17358ead1e-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L359)

<a id="type-4ace17358ead1e-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L362)

<a id="type-4ace17358ead1e-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L363)

<a id="type-4ace17358ead1e-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L364)

<a id="type-4ace17358ead1e-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L367)

<a id="type-4ace17358ead1e-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L370)

<a id="type-4ace17358ead1e-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L371)

<a id="type-4ace17358ead1e-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L372)

<a id="type-4ace17358ead1e-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L381)

<a id="type-d6594d683b44f7"></a> **`CollectiveBuilder`**。

<a id="type-d6594d683b44f7-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L84)

<a id="type-d6594d683b44f7-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L85)

<a id="type-d6594d683b44f7-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L87)

<a id="type-d6594d683b44f7-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L88)

<a id="type-d6594d683b44f7-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L98)

<a id="type-d6594d683b44f7-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L101)

<a id="type-d6594d683b44f7-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L107)

<a id="type-d6594d683b44f7-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L113)

<a id="type-d6594d683b44f7-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L114)

<a id="type-d6594d683b44f7-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L115)

<a id="type-d6594d683b44f7-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L118)

<a id="type-d6594d683b44f7-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L124)

<a id="type-d6594d683b44f7-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L125)

<a id="type-d6594d683b44f7-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L126)

<a id="type-d6594d683b44f7-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L147)

<a id="type-d6594d683b44f7-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L148)

<a id="type-1b25c2fd4e01d5"></a> **`CollectiveBuilder`**。

<a id="type-1b25c2fd4e01d5-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L93)

<a id="type-1b25c2fd4e01d5-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L94)

<a id="type-1b25c2fd4e01d5-1e3c4a"></a> tile 几何 `TileShape_MNK` 在此特化采用 `decltype(take<0,3>(TileShape_MNKL{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L96)

<a id="type-1b25c2fd4e01d5-c5b4c1"></a> 矩阵乘加路径 `TiledMmaSchedule` 在此特化采用 `decltype(get_tiled_mma_schedule())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L111)

<a id="type-1b25c2fd4e01d5-3eb626"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(detail::sm100_make_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, ClusterShape_MNK, UmmaMajorA, UmmaMajorB, TiledMmaSchedule>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L112)

<a id="type-1b25c2fd4e01d5-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L119)

<a id="type-1b25c2fd4e01d5-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L122)

<a id="type-1b25c2fd4e01d5-c57cdd"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(get_tma_atom_A())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L156)

<a id="type-1b25c2fd4e01d5-ba04c0"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(get_tma_atom_B())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L157)

<a id="type-1b25c2fd4e01d5-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L159)

<a id="type-1b25c2fd4e01d5-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L160)

<a id="type-1b25c2fd4e01d5-c33e52"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L161)

<a id="type-1b25c2fd4e01d5-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L164)

<a id="type-1b25c2fd4e01d5-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L165)

<a id="type-1b25c2fd4e01d5-07cb8b"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L166)

<a id="type-1b25c2fd4e01d5-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L196)

<a id="type-5cb42e0a2c566e"></a> **`CollectiveBuilder`**。

<a id="type-5cb42e0a2c566e-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L167)

<a id="type-5cb42e0a2c566e-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L168)

<a id="type-5cb42e0a2c566e-61c158"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L190)

<a id="type-5cb42e0a2c566e-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L191)

<a id="type-5cb42e0a2c566e-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L205)

<a id="type-5cb42e0a2c566e-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L207)

<a id="type-5cb42e0a2c566e-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L208)

<a id="type-5cb42e0a2c566e-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L209)

<a id="type-5cb42e0a2c566e-0042f1"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L214)

<a id="type-5cb42e0a2c566e-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L215)

<a id="type-5cb42e0a2c566e-ad80f3"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L216)

<a id="type-5cb42e0a2c566e-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L219)

<a id="type-5cb42e0a2c566e-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L220)

<a id="type-5cb42e0a2c566e-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L223)

<a id="type-5cb42e0a2c566e-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L226)

<a id="type-5cb42e0a2c566e-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L229)

<a id="type-5cb42e0a2c566e-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L232)

<a id="type-5cb42e0a2c566e-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L235)

<a id="type-5cb42e0a2c566e-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L238)

<a id="type-5cb42e0a2c566e-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L241)

<a id="type-5cb42e0a2c566e-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L242)

<a id="type-5cb42e0a2c566e-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L247)

<a id="type-5cb42e0a2c566e-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L248)

<a id="type-5cb42e0a2c566e-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L249)

<a id="type-5cb42e0a2c566e-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L254)

<a id="type-5cb42e0a2c566e-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L255)

<a id="type-5cb42e0a2c566e-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L260)

<a id="type-5cb42e0a2c566e-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L261)

<a id="type-5cb42e0a2c566e-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L262)

<a id="type-5cb42e0a2c566e-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L264)

<a id="type-5cb42e0a2c566e-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L265)

<a id="type-5cb42e0a2c566e-0353a3"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, Sm1xxBlkScaledConfig::deduce_layoutSFA()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L270)

<a id="type-5cb42e0a2c566e-fc2b3d"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(gemm::TagToStrideB_t<GmemLayoutBTag>{}, Sm1xxBlkScaledConfig::deduce_layoutSFB()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L271)

<a id="type-5cb42e0a2c566e-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L278)

<a id="type-5af59759b92a8c"></a> **`CollectiveBuilder`**。

<a id="type-5af59759b92a8c-cbcb41"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L160)

<a id="type-5af59759b92a8c-22d1c1"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L163)

<a id="type-5af59759b92a8c-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L171)

<a id="type-5af59759b92a8c-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L172)

<a id="type-5af59759b92a8c-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L175)

<a id="type-5af59759b92a8c-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L178)

<a id="type-5af59759b92a8c-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L181)

<a id="type-5af59759b92a8c-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L182)

<a id="type-5af59759b92a8c-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L184)

<a id="type-5af59759b92a8c-b0c73b"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorACompute, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L187)

<a id="type-5af59759b92a8c-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L191)

<a id="type-5af59759b92a8c-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L192)

<a id="type-5af59759b92a8c-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L203)

<a id="type-5af59759b92a8c-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L204)

<a id="type-5af59759b92a8c-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L207)

<a id="type-5af59759b92a8c-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L209)

<a id="type-5af59759b92a8c-42dffc"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorBCompute, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L212)

<a id="type-5af59759b92a8c-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L215)

<a id="type-5af59759b92a8c-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L267)

<a id="type-88c862e6460fed"></a> **`CollectiveBuilder`**。

<a id="type-88c862e6460fed-0c7a15"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `complex<tfloat32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L116)

<a id="type-88c862e6460fed-952095"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `complex<tfloat32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L117)

<a id="type-88c862e6460fed-b053ee"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(detail::sm100_make_trivial_interleaved_complex_tf32_tiled_mma< TileShape_MNK,ClusterShape_MNK,BuilderScheduleTag>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L122)

<a id="type-88c862e6460fed-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L129)

<a id="type-88c862e6460fed-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L132)

<a id="type-88c862e6460fed-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L135)

<a id="type-88c862e6460fed-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L137)

<a id="type-88c862e6460fed-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L138)

<a id="type-88c862e6460fed-0083b5"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L140)

<a id="type-88c862e6460fed-41ce42"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UMMA::Major::K, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L142)

<a id="type-88c862e6460fed-84180c"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::Sm100CollectiveMmaComplexLayoutAtomType<SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L144)

<a id="type-88c862e6460fed-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L155)

<a id="type-88c862e6460fed-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L157)

<a id="type-88c862e6460fed-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L158)

<a id="type-88c862e6460fed-4a61e2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L160)

<a id="type-88c862e6460fed-26db81"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UMMA::Major::K, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L162)

<a id="type-88c862e6460fed-6d0bb0"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::Sm100CollectiveMmaComplexLayoutAtomType<SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L164)

<a id="type-88c862e6460fed-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L215)

<a id="type-88c862e6460fed-d64b9c"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_16dp256b1x`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L223)

<a id="type-71d93f0430c9b3"></a> **`CollectiveBuilder`**。

<a id="type-71d93f0430c9b3-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L138)

<a id="type-71d93f0430c9b3-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L139)

<a id="type-71d93f0430c9b3-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L162)

<a id="type-71d93f0430c9b3-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L163)

<a id="type-71d93f0430c9b3-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L174)

<a id="type-71d93f0430c9b3-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L176)

<a id="type-71d93f0430c9b3-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L177)

<a id="type-71d93f0430c9b3-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L180)

<a id="type-71d93f0430c9b3-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L183)

<a id="type-71d93f0430c9b3-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L186)

<a id="type-71d93f0430c9b3-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L189)

<a id="type-71d93f0430c9b3-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L192)

<a id="type-71d93f0430c9b3-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L195)

<a id="type-71d93f0430c9b3-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L198)

<a id="type-71d93f0430c9b3-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L199)

<a id="type-71d93f0430c9b3-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L204)

<a id="type-71d93f0430c9b3-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L205)

<a id="type-71d93f0430c9b3-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L206)

<a id="type-71d93f0430c9b3-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L214)

<a id="type-71d93f0430c9b3-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L215)

<a id="type-71d93f0430c9b3-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L220)

<a id="type-71d93f0430c9b3-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L221)

<a id="type-71d93f0430c9b3-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L222)

<a id="type-71d93f0430c9b3-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L224)

<a id="type-71d93f0430c9b3-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L225)

<a id="type-71d93f0430c9b3-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L232)

<a id="type-71d93f0430c9b3-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L233)

<a id="type-71d93f0430c9b3-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L234)

<a id="type-71d93f0430c9b3-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L235)

<a id="type-71d93f0430c9b3-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L236)

<a id="type-71d93f0430c9b3-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L237)

<a id="type-71d93f0430c9b3-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L238)

<a id="type-71d93f0430c9b3-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L239)

<a id="type-71d93f0430c9b3-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L261)

<a id="type-3436f3b4123cf4"></a> **`CollectiveBuilder`**。

<a id="type-3436f3b4123cf4-7ef9cc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `complex< bfloat16_t >`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L91)

<a id="type-3436f3b4123cf4-5363bf"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `complex< bfloat16_t >`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L94)

<a id="type-3436f3b4123cf4-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L102)

<a id="type-3436f3b4123cf4-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L103)

<a id="type-3436f3b4123cf4-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L106)

<a id="type-3436f3b4123cf4-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L109)

<a id="type-3436f3b4123cf4-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L112)

<a id="type-3436f3b4123cf4-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L113)

<a id="type-3436f3b4123cf4-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L115)

<a id="type-3436f3b4123cf4-b0c73b"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorACompute, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L118)

<a id="type-3436f3b4123cf4-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L122)

<a id="type-3436f3b4123cf4-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L123)

<a id="type-3436f3b4123cf4-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L134)

<a id="type-3436f3b4123cf4-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L135)

<a id="type-3436f3b4123cf4-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L138)

<a id="type-3436f3b4123cf4-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L140)

<a id="type-3436f3b4123cf4-42dffc"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorBCompute, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L143)

<a id="type-3436f3b4123cf4-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L146)

<a id="type-3436f3b4123cf4-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L200)

<a id="type-bea01cca727528"></a> **`CollectiveBuilder`**。

<a id="type-bea01cca727528-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L79)

<a id="type-bea01cca727528-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L80)

<a id="type-bea01cca727528-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L82)

<a id="type-bea01cca727528-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L83)

<a id="type-bea01cca727528-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L93)

<a id="type-bea01cca727528-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L96)

<a id="type-bea01cca727528-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L103)

<a id="type-bea01cca727528-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L104)

<a id="type-bea01cca727528-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L107)

<a id="type-bea01cca727528-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L109)

<a id="type-bea01cca727528-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L112)

<a id="type-bea01cca727528-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L118)

<a id="type-bea01cca727528-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L119)

<a id="type-bea01cca727528-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L120)

<a id="type-bea01cca727528-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L140)

<a id="type-bea01cca727528-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L141)

<a id="type-c20e4bac6aa8a6"></a> **`CollectiveBuilder`**。

<a id="type-c20e4bac6aa8a6-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L134)

<a id="type-c20e4bac6aa8a6-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L135)

<a id="type-c20e4bac6aa8a6-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L158)

<a id="type-c20e4bac6aa8a6-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L159)

<a id="type-c20e4bac6aa8a6-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L170)

<a id="type-c20e4bac6aa8a6-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L172)

<a id="type-c20e4bac6aa8a6-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L173)

<a id="type-c20e4bac6aa8a6-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L176)

<a id="type-c20e4bac6aa8a6-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L179)

<a id="type-c20e4bac6aa8a6-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L182)

<a id="type-c20e4bac6aa8a6-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L185)

<a id="type-c20e4bac6aa8a6-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L188)

<a id="type-c20e4bac6aa8a6-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L191)

<a id="type-c20e4bac6aa8a6-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L194)

<a id="type-c20e4bac6aa8a6-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L195)

<a id="type-c20e4bac6aa8a6-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L200)

<a id="type-c20e4bac6aa8a6-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L201)

<a id="type-c20e4bac6aa8a6-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L202)

<a id="type-c20e4bac6aa8a6-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L210)

<a id="type-c20e4bac6aa8a6-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L211)

<a id="type-c20e4bac6aa8a6-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L216)

<a id="type-c20e4bac6aa8a6-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L217)

<a id="type-c20e4bac6aa8a6-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L218)

<a id="type-c20e4bac6aa8a6-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L220)

<a id="type-c20e4bac6aa8a6-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L221)

<a id="type-c20e4bac6aa8a6-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L228)

<a id="type-c20e4bac6aa8a6-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L229)

<a id="type-c20e4bac6aa8a6-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L230)

<a id="type-c20e4bac6aa8a6-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L231)

<a id="type-c20e4bac6aa8a6-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L232)

<a id="type-c20e4bac6aa8a6-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L233)

<a id="type-c20e4bac6aa8a6-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L234)

<a id="type-c20e4bac6aa8a6-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L235)

<a id="type-c20e4bac6aa8a6-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L255)

<a id="type-00132dae3df2e0"></a> **`CollectiveBuilder`**。

<a id="type-00132dae3df2e0-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L80)

<a id="type-00132dae3df2e0-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L81)

<a id="type-00132dae3df2e0-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L83)

<a id="type-00132dae3df2e0-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L84)

<a id="type-00132dae3df2e0-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L94)

<a id="type-00132dae3df2e0-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L97)

<a id="type-00132dae3df2e0-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L103)

<a id="type-00132dae3df2e0-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L109)

<a id="type-00132dae3df2e0-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L110)

<a id="type-00132dae3df2e0-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L111)

<a id="type-00132dae3df2e0-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L114)

<a id="type-00132dae3df2e0-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L120)

<a id="type-00132dae3df2e0-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L121)

<a id="type-00132dae3df2e0-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L122)

<a id="type-00132dae3df2e0-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L142)

<a id="type-00132dae3df2e0-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L143)

<a id="type-a6286505222d29"></a> **`CollectiveBuilder`**。

<a id="type-a6286505222d29-7ef9cc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `complex< bfloat16_t >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L91)

<a id="type-a6286505222d29-5363bf"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `complex< bfloat16_t >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L94)

<a id="type-a6286505222d29-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L102)

<a id="type-a6286505222d29-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L103)

<a id="type-a6286505222d29-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L106)

<a id="type-a6286505222d29-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L109)

<a id="type-a6286505222d29-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L112)

<a id="type-a6286505222d29-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L113)

<a id="type-a6286505222d29-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L115)

<a id="type-a6286505222d29-b0c73b"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorACompute, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L118)

<a id="type-a6286505222d29-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L122)

<a id="type-a6286505222d29-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L123)

<a id="type-a6286505222d29-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L134)

<a id="type-a6286505222d29-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L135)

<a id="type-a6286505222d29-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L138)

<a id="type-a6286505222d29-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L140)

<a id="type-a6286505222d29-42dffc"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorBCompute, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L143)

<a id="type-a6286505222d29-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L146)

<a id="type-a6286505222d29-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L199)

<a id="type-8f8fcb3f142a5a"></a> **`CollectiveBuilder`**。

<a id="type-8f8fcb3f142a5a-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L137)

<a id="type-8f8fcb3f142a5a-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L138)

<a id="type-8f8fcb3f142a5a-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L161)

<a id="type-8f8fcb3f142a5a-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L162)

<a id="type-8f8fcb3f142a5a-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L173)

<a id="type-8f8fcb3f142a5a-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L175)

<a id="type-8f8fcb3f142a5a-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L176)

<a id="type-8f8fcb3f142a5a-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L179)

<a id="type-8f8fcb3f142a5a-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L182)

<a id="type-8f8fcb3f142a5a-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L185)

<a id="type-8f8fcb3f142a5a-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L188)

<a id="type-8f8fcb3f142a5a-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L191)

<a id="type-8f8fcb3f142a5a-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L194)

<a id="type-8f8fcb3f142a5a-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L197)

<a id="type-8f8fcb3f142a5a-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L198)

<a id="type-8f8fcb3f142a5a-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L203)

<a id="type-8f8fcb3f142a5a-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L204)

<a id="type-8f8fcb3f142a5a-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L205)

<a id="type-8f8fcb3f142a5a-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L213)

<a id="type-8f8fcb3f142a5a-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L214)

<a id="type-8f8fcb3f142a5a-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L219)

<a id="type-8f8fcb3f142a5a-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L220)

<a id="type-8f8fcb3f142a5a-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L221)

<a id="type-8f8fcb3f142a5a-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L223)

<a id="type-8f8fcb3f142a5a-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L224)

<a id="type-8f8fcb3f142a5a-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L231)

<a id="type-8f8fcb3f142a5a-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L232)

<a id="type-8f8fcb3f142a5a-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L233)

<a id="type-8f8fcb3f142a5a-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L234)

<a id="type-8f8fcb3f142a5a-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L235)

<a id="type-8f8fcb3f142a5a-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L236)

<a id="type-8f8fcb3f142a5a-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L237)

<a id="type-8f8fcb3f142a5a-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L238)

<a id="type-8f8fcb3f142a5a-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L261)

<a id="type-04e91bd02c61b9"></a> **`CollectiveBuilder`**。

<a id="type-04e91bd02c61b9-d0e2fc"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, GmemLayoutATagTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L189)

<a id="type-04e91bd02c61b9-27232a"></a> 全局内存映射 `GmemLayoutScaleTag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, GmemLayoutATagTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L190)

<a id="type-04e91bd02c61b9-048f6d"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L197)

<a id="type-04e91bd02c61b9-99040b"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L198)

<a id="type-04e91bd02c61b9-1e3804"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementAOptionalTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L208)

<a id="type-04e91bd02c61b9-41e168"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementBOptionalTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L209)

<a id="type-04e91bd02c61b9-223654"></a> 元素或操作数表示 `ElementMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L214)

<a id="type-04e91bd02c61b9-a63c72"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L217)

<a id="type-04e91bd02c61b9-401ccd"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L218)

<a id="type-04e91bd02c61b9-01839e"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L221)

<a id="type-04e91bd02c61b9-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L227)

<a id="type-04e91bd02c61b9-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L228)

<a id="type-04e91bd02c61b9-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L231)

<a id="type-04e91bd02c61b9-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L234)

<a id="type-04e91bd02c61b9-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L237)

<a id="type-04e91bd02c61b9-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L238)

<a id="type-04e91bd02c61b9-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L240)

<a id="type-04e91bd02c61b9-b8cb2c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_B(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L241)

<a id="type-04e91bd02c61b9-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L244)

<a id="type-04e91bd02c61b9-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L246)

<a id="type-04e91bd02c61b9-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L247)

<a id="type-04e91bd02c61b9-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L257)

<a id="type-04e91bd02c61b9-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L258)

<a id="type-04e91bd02c61b9-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L261)

<a id="type-04e91bd02c61b9-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L263)

<a id="type-04e91bd02c61b9-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L264)

<a id="type-04e91bd02c61b9-b880c0"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `gemm::TagToStrideA_t<GmemLayoutScaleTag>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L273)

<a id="type-04e91bd02c61b9-61e28d"></a> `VoidShapeScale` 的形状在该实例绑定为 `Shape<Shape<Int<128>, _1>, Shape<Int<64>, _1>, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L275)

<a id="type-04e91bd02c61b9-2fdf1c"></a> `VoidStrideScale` 的步幅描述在该实例绑定为 `Stride<Stride<_0,_1>,Stride<_0, _1>, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L276)

<a id="type-04e91bd02c61b9-09da20"></a> `VoidLayoutScale` 的坐标映射在该实例绑定为 `Layout<VoidShapeScale, VoidStrideScale>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L277)

<a id="type-04e91bd02c61b9-8ea68a"></a> 坐标到存储偏移的映射 `NonVoidLayoutScale` 在此特化采用 `conditional_t< is_void_v<LayoutScale>, VoidLayoutScale, LayoutScale>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L279)

<a id="type-04e91bd02c61b9-fe1dde"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, NonVoidLayoutScale{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L282)

<a id="type-cd6c6ce137c3f0"></a> **`CollectiveBuilder`**。

<a id="type-cd6c6ce137c3f0-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L125)

<a id="type-cd6c6ce137c3f0-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L126)

<a id="type-cd6c6ce137c3f0-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L149)

<a id="type-cd6c6ce137c3f0-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L150)

<a id="type-cd6c6ce137c3f0-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L159)

<a id="type-cd6c6ce137c3f0-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L160)

<a id="type-cd6c6ce137c3f0-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L168)

<a id="type-cd6c6ce137c3f0-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L171)

<a id="type-cd6c6ce137c3f0-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L174)

<a id="type-cd6c6ce137c3f0-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L181)

<a id="type-cd6c6ce137c3f0-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L182)

<a id="type-cd6c6ce137c3f0-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L185)

<a id="type-cd6c6ce137c3f0-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L187)

<a id="type-cd6c6ce137c3f0-23c8d2"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof_bits<ElementB>::value) * AlignmentB / 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L190)

<a id="type-cd6c6ce137c3f0-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L196)

<a id="type-cd6c6ce137c3f0-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L197)

<a id="type-cd6c6ce137c3f0-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L198)

<a id="type-cd6c6ce137c3f0-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L201)

<a id="type-cd6c6ce137c3f0-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L203)

<a id="type-cd6c6ce137c3f0-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L206)

<a id="type-cd6c6ce137c3f0-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L207)

<a id="type-cd6c6ce137c3f0-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L209)

<a id="type-cd6c6ce137c3f0-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L210)

<a id="type-cd6c6ce137c3f0-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L211)

<a id="type-cd6c6ce137c3f0-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L212)

<a id="type-cd6c6ce137c3f0-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L217)

<a id="type-cd6c6ce137c3f0-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L218)

<a id="type-cd6c6ce137c3f0-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L219)

<a id="type-cd6c6ce137c3f0-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L220)

<a id="type-cd6c6ce137c3f0-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L221)

<a id="type-cd6c6ce137c3f0-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L222)

<a id="type-cd6c6ce137c3f0-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L223)

<a id="type-cd6c6ce137c3f0-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L224)

<a id="type-cd6c6ce137c3f0-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L243)

<a id="type-620e303ec9b41a"></a> **`CollectiveBuilder`**。

<a id="type-620e303ec9b41a-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L130)

<a id="type-620e303ec9b41a-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L131)

<a id="type-620e303ec9b41a-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L154)

<a id="type-620e303ec9b41a-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L155)

<a id="type-620e303ec9b41a-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L164)

<a id="type-620e303ec9b41a-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L165)

<a id="type-620e303ec9b41a-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L173)

<a id="type-620e303ec9b41a-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L176)

<a id="type-620e303ec9b41a-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L179)

<a id="type-620e303ec9b41a-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L186)

<a id="type-620e303ec9b41a-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L187)

<a id="type-620e303ec9b41a-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L190)

<a id="type-620e303ec9b41a-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L192)

<a id="type-620e303ec9b41a-23c8d2"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof_bits<ElementB>::value) * AlignmentB / 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L195)

<a id="type-620e303ec9b41a-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L201)

<a id="type-620e303ec9b41a-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L202)

<a id="type-620e303ec9b41a-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L203)

<a id="type-620e303ec9b41a-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L206)

<a id="type-620e303ec9b41a-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L208)

<a id="type-620e303ec9b41a-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L211)

<a id="type-620e303ec9b41a-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L212)

<a id="type-620e303ec9b41a-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L214)

<a id="type-620e303ec9b41a-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L215)

<a id="type-620e303ec9b41a-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L216)

<a id="type-620e303ec9b41a-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L217)

<a id="type-620e303ec9b41a-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L222)

<a id="type-620e303ec9b41a-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L223)

<a id="type-620e303ec9b41a-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L224)

<a id="type-620e303ec9b41a-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L225)

<a id="type-620e303ec9b41a-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L226)

<a id="type-620e303ec9b41a-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L227)

<a id="type-620e303ec9b41a-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L228)

<a id="type-620e303ec9b41a-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L229)

<a id="type-620e303ec9b41a-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L248)

<a id="type-12ec8ed07d7a07"></a> **`CollectiveBuilder`**。

<a id="type-12ec8ed07d7a07-6950df"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L283)

<a id="type-12ec8ed07d7a07-fdc8fb"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L284)

<a id="type-12ec8ed07d7a07-0207dd"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L285)

<a id="type-12ec8ed07d7a07-1be023"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L286)

<a id="type-12ec8ed07d7a07-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L299)

<a id="type-12ec8ed07d7a07-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L300)

<a id="type-12ec8ed07d7a07-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L317)

<a id="type-12ec8ed07d7a07-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L318)

<a id="type-12ec8ed07d7a07-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L322)

<a id="type-12ec8ed07d7a07-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L323)

<a id="type-12ec8ed07d7a07-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L326)

<a id="type-12ec8ed07d7a07-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L329)

<a id="type-12ec8ed07d7a07-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L332)

<a id="type-12ec8ed07d7a07-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L333)

<a id="type-12ec8ed07d7a07-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L334)

<a id="type-12ec8ed07d7a07-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L335)

<a id="type-12ec8ed07d7a07-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L339)

<a id="type-12ec8ed07d7a07-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L340)

<a id="type-12ec8ed07d7a07-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L341)

<a id="type-12ec8ed07d7a07-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L343)

<a id="type-12ec8ed07d7a07-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L345)

<a id="type-12ec8ed07d7a07-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L348)

<a id="type-12ec8ed07d7a07-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L350)

<a id="type-12ec8ed07d7a07-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L362)

<a id="type-12ec8ed07d7a07-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L380)

<a id="type-12ec8ed07d7a07-3b4291"></a> 主循环路径 `MainloopABPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L381)

<a id="type-12ec8ed07d7a07-7c620e"></a> 主循环路径 `MainloopSFPipelineStorage` 在此特化采用 `typename PipelineAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L382)

<a id="type-12ec8ed07d7a07-5befda"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFA< ElementAccumulator, remove_pointer_t<GmemLayoutSFATag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L392)

<a id="type-12ec8ed07d7a07-b62a46"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFB< ElementAccumulator, remove_pointer_t<GmemLayoutSFBTag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L396)

<a id="type-12ec8ed07d7a07-2010af"></a> `BlockTileScale_M` 的编译期表示在该实例绑定为 `Int<size<0>(TileShape_MNK{}) / ScaleGranularityM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L401)

<a id="type-12ec8ed07d7a07-ae1e2d"></a> `BlockTileScale_N` 的编译期表示在该实例绑定为 `Int<size<1>(TileShape_MNK{}) / ScaleGranularityN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L402)

<a id="type-12ec8ed07d7a07-813f03"></a> `BlockTileScale_K` 的编译期表示在该实例绑定为 `Int<size<2>(TileShape_MNK{}) / ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L403)

<a id="type-12ec8ed07d7a07-8620e0"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<BlockTileScale_M, BlockTileScale_N, BlockTileScale_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L405)

<a id="type-a434dc5e0ed9c7"></a> **`CollectiveBuilder`**。

<a id="type-a434dc5e0ed9c7-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L137)

<a id="type-a434dc5e0ed9c7-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L138)

<a id="type-a434dc5e0ed9c7-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L161)

<a id="type-a434dc5e0ed9c7-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L162)

<a id="type-a434dc5e0ed9c7-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L173)

<a id="type-a434dc5e0ed9c7-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L175)

<a id="type-a434dc5e0ed9c7-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L176)

<a id="type-a434dc5e0ed9c7-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L179)

<a id="type-a434dc5e0ed9c7-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L182)

<a id="type-a434dc5e0ed9c7-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L185)

<a id="type-a434dc5e0ed9c7-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L188)

<a id="type-a434dc5e0ed9c7-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L191)

<a id="type-a434dc5e0ed9c7-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L194)

<a id="type-a434dc5e0ed9c7-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L197)

<a id="type-a434dc5e0ed9c7-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L198)

<a id="type-a434dc5e0ed9c7-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L203)

<a id="type-a434dc5e0ed9c7-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L204)

<a id="type-a434dc5e0ed9c7-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L205)

<a id="type-a434dc5e0ed9c7-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L213)

<a id="type-a434dc5e0ed9c7-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L214)

<a id="type-a434dc5e0ed9c7-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L219)

<a id="type-a434dc5e0ed9c7-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L220)

<a id="type-a434dc5e0ed9c7-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L221)

<a id="type-a434dc5e0ed9c7-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L223)

<a id="type-a434dc5e0ed9c7-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L224)

<a id="type-a434dc5e0ed9c7-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L231)

<a id="type-a434dc5e0ed9c7-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L232)

<a id="type-a434dc5e0ed9c7-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L233)

<a id="type-a434dc5e0ed9c7-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L234)

<a id="type-a434dc5e0ed9c7-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L235)

<a id="type-a434dc5e0ed9c7-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L236)

<a id="type-a434dc5e0ed9c7-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L237)

<a id="type-a434dc5e0ed9c7-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L238)

<a id="type-a434dc5e0ed9c7-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L261)

<a id="type-fa612634cd0d4d"></a> **`CollectiveBuilder`**。

<a id="type-fa612634cd0d4d-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L97)

<a id="type-fa612634cd0d4d-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L98)

<a id="type-fa612634cd0d4d-1e3c4a"></a> tile 几何 `TileShape_MNK` 在此特化采用 `decltype(take<0,3>(TileShape_MNKL{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L100)

<a id="type-fa612634cd0d4d-c5b4c1"></a> 矩阵乘加路径 `TiledMmaSchedule` 在此特化采用 `decltype(get_tiled_mma_schedule())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L115)

<a id="type-fa612634cd0d4d-3eb626"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(detail::sm100_make_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, ClusterShape_MNK, UmmaMajorA, UmmaMajorB, TiledMmaSchedule>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L116)

<a id="type-fa612634cd0d4d-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L123)

<a id="type-fa612634cd0d4d-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L126)

<a id="type-fa612634cd0d4d-c57cdd"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(get_tma_atom_A())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L160)

<a id="type-fa612634cd0d4d-ba04c0"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(get_tma_atom_B())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L161)

<a id="type-fa612634cd0d4d-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L163)

<a id="type-fa612634cd0d4d-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L164)

<a id="type-fa612634cd0d4d-c33e52"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L165)

<a id="type-fa612634cd0d4d-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L168)

<a id="type-fa612634cd0d4d-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L169)

<a id="type-fa612634cd0d4d-07cb8b"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L170)

<a id="type-fa612634cd0d4d-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L200)

<a id="type-e96b2c2e77c6cb"></a> **`CollectiveBuilder`**。

<a id="type-e96b2c2e77c6cb-1ad638"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L199)

<a id="type-e96b2c2e77c6cb-661847"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm100_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L200)

<a id="type-e96b2c2e77c6cb-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L217)

<a id="type-e96b2c2e77c6cb-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L218)

<a id="type-e96b2c2e77c6cb-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L222)

<a id="type-e96b2c2e77c6cb-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L223)

<a id="type-e96b2c2e77c6cb-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L226)

<a id="type-e96b2c2e77c6cb-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L229)

<a id="type-e96b2c2e77c6cb-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L232)

<a id="type-e96b2c2e77c6cb-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L233)

<a id="type-e96b2c2e77c6cb-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L234)

<a id="type-e96b2c2e77c6cb-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L235)

<a id="type-e96b2c2e77c6cb-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L240)

<a id="type-e96b2c2e77c6cb-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L241)

<a id="type-e96b2c2e77c6cb-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L242)

<a id="type-e96b2c2e77c6cb-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L244)

<a id="type-e96b2c2e77c6cb-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L246)

<a id="type-e96b2c2e77c6cb-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L249)

<a id="type-e96b2c2e77c6cb-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L251)

<a id="type-e96b2c2e77c6cb-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L263)

<a id="type-e96b2c2e77c6cb-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L278)

<a id="type-e96b2c2e77c6cb-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L279)

<a id="type-7834f63eb8eac8"></a> **`CollectiveBuilder`**。

<a id="type-7834f63eb8eac8-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L83)

<a id="type-7834f63eb8eac8-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L84)

<a id="type-7834f63eb8eac8-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L86)

<a id="type-7834f63eb8eac8-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L87)

<a id="type-7834f63eb8eac8-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L97)

<a id="type-7834f63eb8eac8-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L100)

<a id="type-7834f63eb8eac8-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L107)

<a id="type-7834f63eb8eac8-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L108)

<a id="type-7834f63eb8eac8-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L111)

<a id="type-7834f63eb8eac8-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L113)

<a id="type-7834f63eb8eac8-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L116)

<a id="type-7834f63eb8eac8-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L122)

<a id="type-7834f63eb8eac8-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L123)

<a id="type-7834f63eb8eac8-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L124)

<a id="type-7834f63eb8eac8-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L152)

<a id="type-7834f63eb8eac8-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L153)

<a id="type-95a77f101259d1"></a> **`CollectiveBuilder`**。

<a id="type-95a77f101259d1-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L137)

<a id="type-95a77f101259d1-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L138)

<a id="type-95a77f101259d1-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L161)

<a id="type-95a77f101259d1-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L162)

<a id="type-95a77f101259d1-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L173)

<a id="type-95a77f101259d1-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L175)

<a id="type-95a77f101259d1-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L176)

<a id="type-95a77f101259d1-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L179)

<a id="type-95a77f101259d1-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L182)

<a id="type-95a77f101259d1-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L185)

<a id="type-95a77f101259d1-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L188)

<a id="type-95a77f101259d1-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L191)

<a id="type-95a77f101259d1-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L194)

<a id="type-95a77f101259d1-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L197)

<a id="type-95a77f101259d1-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L198)

<a id="type-95a77f101259d1-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L203)

<a id="type-95a77f101259d1-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L204)

<a id="type-95a77f101259d1-277545"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L205)

<a id="type-95a77f101259d1-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L213)

<a id="type-95a77f101259d1-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L214)

<a id="type-95a77f101259d1-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L219)

<a id="type-95a77f101259d1-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L220)

<a id="type-95a77f101259d1-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L221)

<a id="type-95a77f101259d1-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L223)

<a id="type-95a77f101259d1-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L224)

<a id="type-95a77f101259d1-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L231)

<a id="type-95a77f101259d1-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L232)

<a id="type-95a77f101259d1-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L233)

<a id="type-95a77f101259d1-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L234)

<a id="type-95a77f101259d1-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L235)

<a id="type-95a77f101259d1-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L236)

<a id="type-95a77f101259d1-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L237)

<a id="type-95a77f101259d1-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L238)

<a id="type-95a77f101259d1-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L261)

<a id="type-9f954c490f66e9"></a> **`CollectiveBuilder`**。

<a id="type-9f954c490f66e9-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L93)

<a id="type-9f954c490f66e9-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L94)

<a id="type-9f954c490f66e9-1e3c4a"></a> tile 几何 `TileShape_MNK` 在此特化采用 `decltype(take<0,3>(TileShape_MNKL{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L96)

<a id="type-9f954c490f66e9-c5b4c1"></a> 矩阵乘加路径 `TiledMmaSchedule` 在此特化采用 `decltype(get_tiled_mma_schedule())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L111)

<a id="type-9f954c490f66e9-3eb626"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(detail::sm100_make_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, ClusterShape_MNK, UmmaMajorA, UmmaMajorB, TiledMmaSchedule>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L112)

<a id="type-9f954c490f66e9-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L119)

<a id="type-9f954c490f66e9-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L122)

<a id="type-9f954c490f66e9-c57cdd"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(get_tma_atom_A())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L156)

<a id="type-9f954c490f66e9-ba04c0"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(get_tma_atom_B())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L157)

<a id="type-9f954c490f66e9-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L159)

<a id="type-9f954c490f66e9-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L160)

<a id="type-9f954c490f66e9-c33e52"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L161)

<a id="type-9f954c490f66e9-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L164)

<a id="type-9f954c490f66e9-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L165)

<a id="type-9f954c490f66e9-07cb8b"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L166)

<a id="type-9f954c490f66e9-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L196)

<a id="type-b07f3bf7bba6af"></a> **`CollectiveBuilder`**。

<a id="type-b07f3bf7bba6af-cbcb41"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L147)

<a id="type-b07f3bf7bba6af-22d1c1"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L148)

<a id="type-b07f3bf7bba6af-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L153)

<a id="type-b07f3bf7bba6af-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L154)

<a id="type-b07f3bf7bba6af-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L157)

<a id="type-b07f3bf7bba6af-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L160)

<a id="type-b07f3bf7bba6af-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L163)

<a id="type-b07f3bf7bba6af-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L164)

<a id="type-b07f3bf7bba6af-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L166)

<a id="type-b07f3bf7bba6af-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L169)

<a id="type-b07f3bf7bba6af-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L173)

<a id="type-b07f3bf7bba6af-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L174)

<a id="type-b07f3bf7bba6af-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L185)

<a id="type-b07f3bf7bba6af-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L186)

<a id="type-b07f3bf7bba6af-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L189)

<a id="type-b07f3bf7bba6af-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L191)

<a id="type-b07f3bf7bba6af-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L194)

<a id="type-b07f3bf7bba6af-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L197)

<a id="type-b07f3bf7bba6af-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L242)

<a id="type-a2563d0a82fa4b"></a> **`CollectiveBuilder`**。

<a id="type-a2563d0a82fa4b-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L204)

<a id="type-a2563d0a82fa4b-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L205)

<a id="type-a2563d0a82fa4b-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L223)

<a id="type-a2563d0a82fa4b-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L224)

<a id="type-a2563d0a82fa4b-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L228)

<a id="type-a2563d0a82fa4b-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L229)

<a id="type-a2563d0a82fa4b-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L232)

<a id="type-a2563d0a82fa4b-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L235)

<a id="type-a2563d0a82fa4b-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L238)

<a id="type-a2563d0a82fa4b-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L239)

<a id="type-a2563d0a82fa4b-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L240)

<a id="type-a2563d0a82fa4b-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L241)

<a id="type-a2563d0a82fa4b-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L246)

<a id="type-a2563d0a82fa4b-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L247)

<a id="type-a2563d0a82fa4b-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L248)

<a id="type-a2563d0a82fa4b-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L250)

<a id="type-a2563d0a82fa4b-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L252)

<a id="type-a2563d0a82fa4b-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L255)

<a id="type-a2563d0a82fa4b-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L257)

<a id="type-a2563d0a82fa4b-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L272)

<a id="type-a2563d0a82fa4b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L273)

<a id="type-a2563d0a82fa4b-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L294)

<a id="type-a2563d0a82fa4b-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L295)

<a id="type-ed9264f75fbee4"></a> **`CollectiveBuilder`**。

<a id="type-ed9264f75fbee4-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L319)

<a id="type-ed9264f75fbee4-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L320)

<a id="type-ed9264f75fbee4-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L338)

<a id="type-ed9264f75fbee4-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L339)

<a id="type-ed9264f75fbee4-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L340)

<a id="type-ed9264f75fbee4-9a4f3d"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMmaRaw> < 8, uint8_t, ElementAMmaRaw>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L344)

<a id="type-ed9264f75fbee4-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L345)

<a id="type-ed9264f75fbee4-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L346)

<a id="type-ed9264f75fbee4-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L349)

<a id="type-ed9264f75fbee4-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L350)

<a id="type-ed9264f75fbee4-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L353)

<a id="type-ed9264f75fbee4-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L356)

<a id="type-ed9264f75fbee4-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L359)

<a id="type-ed9264f75fbee4-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L362)

<a id="type-ed9264f75fbee4-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L363)

<a id="type-ed9264f75fbee4-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L364)

<a id="type-ed9264f75fbee4-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L367)

<a id="type-ed9264f75fbee4-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L370)

<a id="type-ed9264f75fbee4-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L371)

<a id="type-ed9264f75fbee4-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L372)

<a id="type-ed9264f75fbee4-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L381)

[返回SM100 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
