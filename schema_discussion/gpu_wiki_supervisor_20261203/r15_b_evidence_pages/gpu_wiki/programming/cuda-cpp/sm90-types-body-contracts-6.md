# SM90 · 类型如何绑定到实现（6）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-17c2f8b2ea25a8"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L417)

<a id="body-53f4e86bd710ad"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L331)

<a id="body-3bd30769d937a4"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L336)

<a id="body-a36039a94f446a"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L340)

<a id="body-fedd90061b52e1"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L425)

<a id="body-ea428067bbdeee"></a> `Params`。`TMA_Scale` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L325)

<a id="body-b766f36cd60372"></a> `Params`。`TensorD` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `ElementD`, `LayoutD`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L164)

<a id="body-29ce9090704758"></a> `Params`。`TensorDeltaA` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `ElementDA`, `LayoutDelta`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L184)

<a id="body-32bdab6a0f3123"></a> `Params`。`TensorDelta` 通过 `make_tensor` 把存储与布局合成 view。参与该映射的实参包括 `Element`, `LayoutDelta`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L181)

<a id="body-a6dddeee2bae57"></a> `Params`。`TensorMaps` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `IsLoad`, `cute::TmaDescriptor*`, `cute::tuple<>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L666)

<a id="body-8b0dce9bee26b9"></a> `Params`。`TensorMaps` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `IsLoad`, `cute::tuple<>`, `cute::TmaDescriptor*`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L556)

<a id="body-eecf94aca48ecf"></a> `Params`。`TensorMaps` 通过 `tuple` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `tensormaps_type<Op0, IsLoad>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L910)

<a id="body-6feb15ed20788d"></a> `Params`。`TensorMaps` 通过 `tuple` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `tensormaps_type<Op0,IsLoad>`, `tensormaps_type<Op1,IsLoad>`, `tensormaps_type<Op2,IsLoad>`, `tensormaps_type<Op3,IsLoad>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L1200)

<a id="body-f4e860fa1d7988"></a> `Params`。`TensorMaps` 通过 `tuple` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `tensormaps_type<Op0,IsLoad>`, `tensormaps_type<Op1,IsLoad>`, `tensormaps_type<Op2,IsLoad>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L1084)

<a id="body-2eeeb0301db7b1"></a> `Params`。`TensorMaps` 通过 `tuple` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `tensormaps_type<Op0,IsLoad>`, `tensormaps_type<Op1,IsLoad>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L987)

<a id="body-9ee4413f10cd67"></a> `Params`。`TensorShapeA` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L273)

<a id="body-673e24045bd7f3"></a> `Params`。`TensorShapeA` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L274)

<a id="body-bca9c3b465896b"></a> `Params`。`TensorShapeA` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L273)

<a id="body-b71abd8f9bea27"></a> `Params`。`TensorShapeB` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L277)

<a id="body-fdfd9494c1114c"></a> `Params`。`TensorShapeB` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L278)

<a id="body-0bb3bd558409f6"></a> `Params`。`TensorShapeB` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `StrideB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L277)

<a id="body-9a515f7b54ff8e"></a> `Sm90AuxAllReduce`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L51)

<a id="body-05ce3628ed00b4"></a> `Sm90AuxArrayLoad`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L631)

<a id="body-b22581f71287b4"></a> `Sm90AuxArrayStore`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L524)

<a id="body-ccde55dbfe3c66"></a> `Sm90AuxLoad`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L224)

<a id="body-d6783212c7fa2c"></a> `Sm90AuxLoad`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L224)

<a id="body-8c539687227329"></a> `Sm90AuxLoad`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L157)

<a id="body-d32f088ab05eb6"></a> `Sm90AuxLoad`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L224)

<a id="body-05054c6e211b1a"></a> `Sm90AuxLoad`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L224)

<a id="body-46ca72ff59d4ea"></a> `Sm90AuxStore`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L82)

<a id="body-bd0a733dcf2452"></a> `Sm90AuxStore`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L82)

<a id="body-6dc3aae95d092a"></a> `Sm90AuxStore`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L82)

<a id="body-a643af35a5809b"></a> `Sm90AuxStore`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L82)

<a id="body-4ad1ca28428327"></a> `Sm90AuxStore`。`SmemLayout` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L82)

<a id="body-56c5082e7dc7a7"></a> `Sm90GemmSparseConfig`。`TensorEAtom` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `(IsF8 &#124;&#124; IsI8)`, `TensorEAtom_8bit`, `cute::conditional_t<IsTF32, TensorEAtom_32bit, TensorEAtom_16bit>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L117)

<a id="body-7dbc5967d3c242"></a> `Sm90GemmSparseConfig`。`TensorEAtom` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `(IsF8 &#124;&#124; IsI8)`, `TensorEAtom_8bit`, `cute::conditional_t<IsTF32, TensorEAtom_32bit, TensorEAtom_16bit>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L117)

<a id="body-73b1e7af87cfcb"></a> `Sm90GemmSparseConfig`。`TensorEAtom` 通过 `conditional_t` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `(IsF8 &#124;&#124; IsI8)`, `TensorEAtom_8bit`, `cute::conditional_t<IsTF32, TensorEAtom_32bit, TensorEAtom_16bit>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L117)

<a id="body-8510463d42ac6c"></a> `Sm90SsdBuilder`。`CollectiveEpilogue` 通过 `SsdEpilogue` 控制回写和归约，模板实参按此版声明的顺序为 `ElementAcc`, `ElementY`, `TileShape`, `EpilogueTile`, `SmemLayoutX`, `SmemLayoutY`, `SmemLayoutPartialY`, `CollectiveMainloop::SmemLayoutP`, `SmemLayoutZ`, `StagesX`, `StagesY`, `StagesZ`, `HAS_D`, `D_HAS_HDIM`, `HAS_Z`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L106)

<a id="body-de032b3ad2e9b2"></a> `Sm90VisitorImpl`。`EmptyTensorMapCallbacks` 通过 `TensorMapCallbacksImpl` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cute::tuple<>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L696)

<a id="body-bbfd2fff9bfd19"></a> `Sm90VisitorImplBase`。`TensorMaps` 通过 `tensormaps_tuple_for` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `IsLoad`, `Ops...`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L494)

<a id="body-1af245da5ddb19"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L148)

<a id="body-4e10340402d35b"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L148)

<a id="body-202b944649c5a4"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L148)

<a id="body-f81a2dd703de66"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L148)

<a id="body-833f8eae354106"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L148)

<a id="body-00df02ac3efc9d"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L148)

<a id="body-339e2e92632a52"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L148)

<a id="body-103d11f8b3be02"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L148)

<a id="body-fab9517b609794"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L148)

<a id="body-35f96c24c03d72"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L148)

<a id="body-f3b793d954cc5e"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L147)

<a id="body-0503df7d2b7d13"></a> `TileSchedulerResponseGetter`。`TileScheduler` 通过 `TileSchedulerSelector` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `SchedulerTag`, `ArchTag`, `TileShape`, `ClusterShape`, `8`, `cute::conditional_t<cute::is_same_v<SchedulerTag, void>, void, ProblemShape>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L147)

<a id="body-beab75fe210a8a"></a> `bf16`。`bf16` 在编译时由 `cute` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kda_fwd_sm90_safe_gate.cu#L24)

<a id="body-119b436b650230"></a> `bf16`。`bf16` 在编译时由 `cute` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kda_fwd_sm90.cu#L126)

<a id="body-0de5508c616729"></a> `group_gemm`。`KernelSchedule` 通过 `conditional` 设置任务调度，模板实参按此版声明的顺序为 `is_fp8`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8FastAccum`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L95)

<a id="body-b94f9b75c73a32"></a> `group_gemm`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `ColumnMajor` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L31)

<a id="body-61960cd4fca1b2"></a> `group_gemm`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `RowMajor` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L34)

<a id="body-ca09dd368f8afa"></a> `sm90`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `ModelType::MODEL1, 128`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/instantiations/model1_persistent_h128.cu#L5)

<a id="body-17cf9b94691e8b"></a> `sm90`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `ModelType::MODEL1, 64`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/instantiations/model1_persistent_h64.cu#L5)

<a id="body-91c8627c609729"></a> `sm90`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `ModelType::V32, 128`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/instantiations/v32_persistent_h128.cu#L5)

<a id="body-c6beaaa064f37f"></a> `sm90`。在 `run_flash_splitkv_mla_fp8_sparse_kernel` 实例中显式绑定 `ModelType::V32, 64`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/instantiations/v32_persistent_h64.cu#L5)

<a id="body-219592cd684d04"></a> `sm90`。在 `run_flash_splitkv_mla_kernel` 实例中显式绑定 `cutlass::bfloat16_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/instantiations/bf16.cu#L6)

<a id="body-933ded746251ce"></a> `sm90`。在 `run_flash_splitkv_mla_kernel` 实例中显式绑定 `cutlass::half_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/instantiations/fp16.cu#L7)

<a id="body-a19bc65f4562a8"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `512, false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/instantiations/phase1_k512.cu#L8)

<a id="body-360a91391d2cdd"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `512, false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/fwd.cu#L17)

<a id="body-9f18113b4c94db"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `512, true`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/instantiations/phase1_k512_topklen.cu#L8)

<a id="body-8952f89bd9a892"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `512, true`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/fwd.cu#L15)

<a id="body-fdbbd996996886"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `576, false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/fwd.cu#L23)

<a id="body-fecb161ca652b9"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `576, false`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/instantiations/phase1_k576.cu#L6)

<a id="body-0a1db649a7a4e8"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `576, true`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/instantiations/phase1_k576_topklen.cu#L6)

<a id="body-e78581a022f2cc"></a> `sm90`。在 `run_fwd_phase1_kernel` 实例中显式绑定 `576, true`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/fwd.cu#L21)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
