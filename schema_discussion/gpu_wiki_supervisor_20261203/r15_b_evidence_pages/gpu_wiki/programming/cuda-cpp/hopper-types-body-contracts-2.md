# HOPPER · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-326324d6c5665b"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::bfloat16_t, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine.cu#L12)

<a id="body-c67936f8e74024"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::bfloat16_t, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L399)

<a id="body-9c0b020e986fd2"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::half_t, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine.cu#L10)

<a id="body-2970fc1184f0ac"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::half_t, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L407)

<a id="body-212ff925e3e74a"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::half_t, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine.cu#L9)

<a id="body-06d41182864cae"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::half_t, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L405)

<a id="body-b0efad571bb323"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `float, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine.cu#L7)

<a id="body-a359ccb0a6fbc9"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `float, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L395)

<a id="body-4315357d3d15c7"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `float, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine.cu#L6)

<a id="body-f2ef21d85b1c4b"></a> 在 `run_mha_fwd_combine_` 实例中显式绑定 `float, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L393)

<a id="body-8239b34e13f0b7"></a> 在 `run_mha_fwd_constexpr` 实例中显式绑定 `Arch, Split, PagedKVNonTMA, PackGQA, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api.cpp#L379)

<a id="body-f593b80a0d358e"></a> `CollectiveEpilogueBwd`。`SmemLayoutdKVtTMA` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `TileShape_MNK`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L54)

<a id="body-4e9a89979d4ca6"></a> `CollectiveEpilogueBwd`。`SmemLayoutdKVt` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `TileShape_MNK`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L69)

<a id="body-6629346fbbcb34"></a> `CollectiveEpilogueFwd`。`ShapeLSEPacked` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `!PackGQA`, `cute::Shape<int32_t, int32_t, int32_t, int32_t>`, `cute::Shape<cute::Shape<int32_t, int32_t>, int32_t, int32_t, int32_t>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L89)

<a id="body-fa16724b06c409"></a> `CollectiveEpilogueFwd`。`ShapeOPacked` 通过 `conditional_t` 构造层级的形状，模板实参按此版声明的顺序为 `!PackGQA`, `ShapeO`, `cute::Shape<cute::Shape<int32_t, int32_t>, int32_t, int32_t, int32_t, int32_t>`。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L86)

<a id="body-a1420e8fae2ffc"></a> `ElementEpilogue`。`EpilogueThreadOp` 通过 `LinearCombination` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `ElementD`, `1`, `ElementAccumulator`, `ElementEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`, `cutlass::FloatRoundStyle::round_to_nearest`, `ElementC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/gett_kernel.cuh#L86)

<a id="body-ebed7c925c8d82"></a> `ElementEpilogue`。`EpilogueThreadOp` 通过 `LinearCombination` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `ElementD`, `1`, `ElementAccumulator`, `ElementEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`, `cutlass::FloatRoundStyle::round_to_nearest`, `ElementC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/gett_kernel.cuh#L86)

<a id="body-616cf42ff060c0"></a> `ExampleRunner`。`CollectiveMainloop` 通过 `CollectiveMma` 控制乘加主循环，模板实参按此版声明的顺序为 `DispatchPolicy`, `TileShape`, `ElementA`, `cutlass::gemm::TagToStrideA_t<LayoutA>`, `ElementB`, `cutlass::gemm::TagToStrideB_t<LayoutB>`, `TiledMma`, `GmemTiledCopyA`, `SmemLayoutAtomA`, `void`, `cute::identity`, `GmemTiledCopyB`, `SmemLayoutAtomB`, `void`, `cute::identity`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L459)

<a id="body-def3fffcd2c4f4"></a> `ExampleRunner`。`CollectiveMainloop` 通过 `CollectiveMma` 控制乘加主循环，模板实参按此版声明的顺序为 `DispatchPolicy`, `TileShape`, `ElementA`, `cutlass::gemm::TagToStrideA_t<LayoutA>`, `ElementB`, `cutlass::gemm::TagToStrideB_t<LayoutB>`, `TiledMma`, `GmemTiledCopyA`, `SmemLayoutAtomA`, `void`, `cute::identity`, `GmemTiledCopyB`, `SmemLayoutAtomB`, `void`, `cute::identity`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L459)

<a id="body-e2bf350987bf14"></a> `ExampleRunner`。`CollectiveMainloop` 通过 `CollectiveMma` 控制乘加主循环，模板实参按此版声明的顺序为 `DispatchPolicy`, `TileShape`, `ElementA`, `cutlass::gemm::TagToStrideA_t<LayoutA>`, `ElementB`, `cutlass::gemm::TagToStrideB_t<LayoutB>`, `TiledMma`, `GmemTiledCopyA`, `SmemLayoutAtomA`, `void`, `cute::identity`, `GmemTiledCopyB`, `SmemLayoutAtomB`, `void`, `cute::identity`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L459)

<a id="body-60d3b856639c99"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `DoTime`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L670)

<a id="body-c002e6dfcd911f"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `DoTime`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L670)

<a id="body-80ef358d5cb1f9"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `DoTime`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L670)

<a id="body-28a05569060952"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L682)

<a id="body-57a4ea00a94673"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L723)

<a id="body-1da5be57e71fdb"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L725)

<a id="body-72e5e0757d682b"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L682)

<a id="body-42a09a1e8cac6b"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L723)

<a id="body-a579f44f862b5b"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L725)

<a id="body-951587c66b67d9"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L682)

<a id="body-17e93dda38b94a"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L723)

<a id="body-1a6df5db516548"></a> `ExampleRunner`。在 `run_gemm` 实例中显式绑定 `false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L725)

<a id="body-7238fefe4e600d"></a> `FmhaBuilder`。`Kernel` 通过 `FmhaBuilder` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `LayoutQ`, `LayoutK`, `LayoutV`, `Fusion`, `cutlass::gemm::KernelTmaWarpSpecializedCooperative`, `Options...`, `Option<Tag::kIsPersistent, true_type>`, `Option<Tag::kLoadsQSeparately, true_type>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L146)

<a id="body-87e8a7fac278ab"></a> `FmhaBuilder`。`Kernel` 通过 `FmhaBuilder` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `Element`, `ElementAccumulatorQK`, `ElementAccumulatorPV`, `TileShape`, `LayoutQ`, `LayoutK`, `LayoutV`, `Fusion`, `cutlass::gemm::KernelTmaWarpSpecializedCooperative`, `Options...`, `Option<Tag::kIsPersistent, true_type>`, `Option<Tag::kLoadsQSeparately, true_type>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L146)

<a id="body-d134df5b540cae"></a> `FmhaBwdMainloopTmaWarpSpecialized`。`SmemLayoutDS` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Layout_MN_INTER_Atom`, `Element`, `_1`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L162)

<a id="body-d8db994147fa48"></a> `FmhaBwdMainloopTmaWarpSpecialized`。`SmemLayoutDS` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Layout_MN_INTER_Atom`, `Element`, `_1`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L162)

<a id="body-58bf6a237e4116"></a> `FmhaMainloopTma`。`kClusterM` 通过 `find_option_t` 固定或推导 cluster 维数，模板实参按此版声明的顺序为 `Tag::kClusterM`, `Int<1>`, `Options...`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L62)

<a id="body-b3200f73a464ec"></a> `FmhaMainloopTma`。`kClusterM` 通过 `find_option_t` 固定或推导 cluster 维数，模板实参按此版声明的顺序为 `Tag::kClusterM`, `Int<1>`, `Options...`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L62)

<a id="body-4acaa74ffa00a6"></a> `PackGQAManager`。`TensorType` 在编译时由 `Engine` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L62)

<a id="body-5f87311188e77d"></a> `PagedKVManager`。`TensorKV` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `Element`, `ShapeKV`, `StrideKV`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L61)

<a id="body-d960672b3991f2"></a> `PagedKVManager`。`TensorPageTable` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `ShapePageTable`, `StridePageTable`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L60)

<a id="body-5963c486dec4c3"></a> `PagedKVManager`。`TensortKpK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Stride`, `_0`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L64)

<a id="body-63050a5825a2b4"></a> `PagedKVManager`。`TensortVpV` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Stride`, `_0`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L66)

<a id="body-954544e91b9c2e"></a> `PermuteTraits`。`ShapeProfile` 通过 `PermuteTraits` 构造层级的形状，模板实参按此版声明的顺序为 `Permute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L95)

<a id="body-46c5929caf2394"></a> `PermuteTraits`。`ShapeProfile` 通过 `PermuteTraits` 构造层级的形状，模板实参按此版声明的顺序为 `Permute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L95)

<a id="body-fbc3ae91122a15"></a> `PermuteTraits`。`ShapeProfile` 通过 `tuple` 构造层级的形状，模板实参按此版声明的顺序为 `tuple<X>`, `tuple<X>`, `tuple<X>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L90)

<a id="body-1d85376fde7958"></a> `PermuteTraits`。`ShapeProfile` 通过 `tuple` 构造层级的形状，模板实参按此版声明的顺序为 `tuple<X>`, `tuple<X>`, `tuple<X>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L90)

<a id="body-787614ef4f8aa2"></a> `Rotary`。`TensormR` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `Element`, `ShapeRotary`, `_0`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L122)

<a id="body-364457580bb18f"></a> `Rotary`。`TensortRgRCont` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Element`, `_0`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L131)

<a id="body-804be6f5c415ed"></a> `Rotary`。`TensortRgR` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Element`, `_0`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L126)

<a id="body-0a47bd48b8970a"></a> `cutlass`。`GatedOutputStride` 通过 `conditional_t` 指定各坐标轴单位步长，模板实参按此版声明的顺序为 `cutlass::detail::is_major<ModeIndex, InputStride>()`, `decltype(replace<ModeIndex>(InputStride{}, cute::Stride<cute::_1,cute::_8>{}))`, `decltype(replace<ModeIndex>(InputStride{}, cute::Stride< int64_t, int64_t>{}))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L52)

<a id="body-58b8750e8cf715"></a> `cutlass`。`GatedStride` 通过 `conditional_t` 指定各坐标轴单位步长，模板实参按此版声明的顺序为 `cutlass::detail::is_major<ModeIndex, InputStride>()`, `decltype(replace<ModeIndex>(InputStride{}, cute::Stride<cute::_1,int64_t,cute::_8>{}))`, `decltype(replace<ModeIndex>(InputStride{}, cute::Stride< int64_t,int64_t, int64_t>{}))`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_builder.hpp#L45)

<a id="body-52a9d1c52df68e"></a> `is_constant_pred`。`ShapeProfile` 通过 `PermuteTraits` 构造层级的形状，模板实参按此版声明的顺序为 `Permute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L145)

<a id="body-64b156b81ed3fc"></a> `is_constant_pred`。`ShapeProfile` 通过 `PermuteTraits` 构造层级的形状，模板实参按此版声明的顺序为 `Permute`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L145)

<a id="body-aceb5b403901c8"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 128, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1306)

<a id="body-ac6b1e889958af"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 192, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1309)

<a id="body-1c0f3393c83e3c"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 256, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1312)

<a id="body-6704b76e8dc6ba"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1300)

<a id="body-8505d8cee2d752"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 96, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1303)

<a id="body-baef2b599a401c"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 128, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1287)

<a id="body-ace2a3d0e08647"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 192, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1290)

<a id="body-272e8a4cc81f8d"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 256, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1293)

<a id="body-9d3ef41fdc62ef"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1281)

<a id="body-7dec00a169e55e"></a> `tsa`。在 `run_mha_bwd_` 实例中显式绑定 `Arch, cutlass::half_t, 96, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1284)

<a id="body-8efe696c31ab07"></a> `tsa`。在 `run_mha_bwd_constexpr` 实例中显式绑定 `Arch, Has_softcap`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L1325)

<a id="body-7102900eac12e2"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 128, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L409)

<a id="body-9f294b62ae7a7e"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L416)

<a id="body-2d3809e0e456cd"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 192, 192, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L420)

<a id="body-a4ebc6f8d4798f"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 256, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L424)

<a id="body-bf2199d6834489"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 64, 64, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L403)

<a id="body-3346704fc46956"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `90, cutlass::float_e4m3_t, 96, 96, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L406)

<a id="body-d0b31788f0de62"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 128, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L342)

<a id="body-8b498ebb6a2fe4"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 192, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L349)

<a id="body-bfd305eb8cd302"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 192, 192, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L353)

<a id="body-d15c338fd04d05"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 256, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L357)

<a id="body-aa7945db744c40"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L331)

<a id="body-1cca2d1a6b67c0"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, 512, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L329)

<a id="body-e29434c5649851"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 64, 64, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L335)

<a id="body-d037d1a6508010"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::bfloat16_t, 96, 96, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L339)

<a id="body-3d84a2588d2055"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 128, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L379)

<a id="body-be5b63bc822a2f"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 192, 128, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L386)

<a id="body-efaf8ea4c3d294"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 192, 192, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L390)

<a id="body-8c4ed63b92a6b5"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 256, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L394)

<a id="body-7cd62028d185c8"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, 256, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L368)

<a id="body-8d151ddf9b8417"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, 512, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L366)

<a id="body-e53000a86eff79"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 64, 64, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L372)

<a id="body-9ef4014d627c2d"></a> `tsa`。在 `run_mha_fwd_` 实例中显式绑定 `Arch, cutlass::half_t, 96, 96, Split, PagedKVNonTMA, Has_softcap, PackGQA`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L376)

<a id="body-af1e2e61ceb9d5"></a> `tsa`。在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::bfloat16_t, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L466)

<a id="body-b1a421a6a5e723"></a> `tsa`。在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::bfloat16_t, float, 64`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L464)

<a id="body-26a10e85d84fc0"></a> `tsa`。在 `run_mha_fwd_combine_` 实例中显式绑定 `cutlass::half_t, float, 128`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_api_stable.cpp#L472)

[返回HOPPER 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
