# SM90 collective · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input · `CollectiveMma`

<a id="gate-8f42536eb96528b5"></a> `(size<0>(TileShape{}) % size<0>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 213 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L213)

<a id="gate-68eae7583ed0eaf5"></a> `(size<1>(TileShape{}) % size<0>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L211)

<a id="gate-c4df0b4d73d24a13"></a> `(size<1>(TileShape{}) % size<0>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L211)

<a id="gate-38bb1b59b4ed16c8"></a> `(size<1>(TileShape{}) % size<0>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 217 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L217)

<a id="gate-3928cc37828d634f"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L216)

<a id="gate-00fab404d38b11ca"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L216)

<a id="gate-55259ea5833c4bc1"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 222 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L222)

<a id="gate-bc3e0518e8df3754"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L208)

<a id="gate-ea1db7729049c586"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L208)

<a id="gate-073c5cc7f3187074"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 214 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L214)

<a id="gate-d7f05bc96dbc6509"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L212)

<a id="gate-abbfc66d395be8fb"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L212)

<a id="gate-3681b59c987bceb5"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 218 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L218)

<a id="gate-0e9d361dafe2102e"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L228)

<a id="gate-4ab4a80745f40f9a"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L228)

<a id="gate-6ec74abf90d2f0b8"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 234 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L234)

<a id="gate-26ea62aa64566fde"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@e8ecfad7 第 265 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L265)

<a id="gate-28233e35210a4527"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@f3fde583 第 265 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L265)

<a id="gate-0d3b2a7bec9ec3c1"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@df18f5e4 第 271 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L271)

<a id="gate-20ed4fd4e54df2c1"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L232)

<a id="gate-1e427f588e964a0e"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 232 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L232)

<a id="gate-eedaf4de2ade3cee"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 238 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L238)

<a id="gate-9b3dc10cdea708c1"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L234)

<a id="gate-2b5084c5ccc924d6"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 234 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L234)

<a id="gate-a69b270678754bb9"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 240 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L240)

<a id="gate-14f825ca9a5d5d8a"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L121)

<a id="gate-581c8ff4b0319ad1"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L121)

<a id="gate-f362e64d30dc4175"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@df18f5e4 第 127 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L127)

<a id="gate-a8d1b6ceb6d6389b"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L206)

<a id="gate-cb59a533b971d54b"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L206)

<a id="gate-2d16e662892e28c8"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 212 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L212)

<a id="gate-1ccf93e1eeb6374b"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L210)

<a id="gate-2c73eefb9e31aa5f"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L210)

<a id="gate-b7f202bc8c28ecae"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 216 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L216)

<a id="gate-e361557caa704595"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L214)

<a id="gate-bfe80b1be4697ea2"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L214)

<a id="gate-309a2f648de828b9"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@df18f5e4 第 220 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L220)

<a id="gate-f31a68b38a8b7e9e"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [cutlass@e8ecfad7 第 239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L239)

<a id="gate-c54d4fb2ed742b46"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [cutlass@f3fde583 第 239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L239)

<a id="gate-28e8374fe27b05ce"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [cutlass@df18f5e4 第 245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L245)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::can_implement`

<a id="gate-c12e0a48d7b7d2e2"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L622)

<a id="gate-362be4cc648abf05"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 626 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L626)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::get_workspace_size`

<a id="gate-c2d40ac08502b141"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 554 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L554)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::load`

<a id="gate-d53a7d7b5a40e57d"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L723)

<a id="gate-9f1c1b13be363d99"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L834)

<a id="gate-e9b749342e69e814"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L838)

<a id="gate-bc4a496ccff47135"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)` 生效时，`sizeof...(TMs)` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 715 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L715)

<a id="gate-9f117d9dc6887f85"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`sizeof...(TMs)` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 718 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L718)

<a id="gate-89241e8afd4f9206"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`sizeof...(TMs)` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L721)

<a id="gate-55632e5fd9319504"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)` 生效时，`sizeof...(Ts)` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 714 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L714)

<a id="gate-ca279f5c63eaaed7"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`sizeof...(Ts)` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L717)

<a id="gate-2b9774255ea4416f"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`sizeof...(Ts)` 必须等于 `4`。 [flashinfer@0cb2bc9b 第 720 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L720)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::load_init`

<a id="gate-b6423e3d2432f709"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L695)

<a id="gate-a857206a3faf74c4"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L699)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::mma`

<a id="gate-5e85a965f43136b6"></a> `SwappedSmemCopyAtomA` 必须排除void 类型条件。 [flashinfer@0cb2bc9b 第 891 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L891)

<a id="gate-78b11c4dc97e211f"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 966 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L966)

<a id="gate-4f7e36599bd0f772"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 967 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L967)

<a id="gate-577f74d120b90e8e"></a> `K_BLOCK_MAX` 最小为 `4`。 [flashinfer@0cb2bc9b 第 1009 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1009)

<a id="gate-f1f82874ef1ea999"></a> `SwappedSmemCopyAtomB` 必须满足void 类型条件。 [flashinfer@0cb2bc9b 第 894 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L894)

<a id="gate-845a3de85abba0f2"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L885)

<a id="gate-b22c94b1143da09c"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 886 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L886)

<a id="gate-d1b71c04cc90328d"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 887 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L887)

<a id="gate-afde607678555aa8"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 889 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L889)

<a id="gate-620659ee718546ce"></a> `FrgTensorC` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L884)

<a id="gate-8222f16380a06ead"></a> `tCrA_mma 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 962 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L962)

<a id="gate-69abaa6e78430218"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 960 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L960)

<a id="gate-d817cfa91af546e6"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 963 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L963)

<a id="gate-a174d8d904f61d90"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 961 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L961)

<a id="gate-c7b60e5ba4665a38"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 964 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L964)

<a id="gate-29f822dcd40dc0cc"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [flashinfer@0cb2bc9b 第 965 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L965)

<a id="gate-88989985a792996f"></a> 同时满足：（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [flashinfer@0cb2bc9b 第 915 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L915)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::tensormaps_cp_fence_release`

<a id="gate-dd7c67358a9c6ef1"></a> 当 `条件分支 (TensormapUpdateShapesStridesForAandScale)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支，条件分支 (KernelConversionMode != ConversionMode::DirectConvert)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1568 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1568)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::tensormaps_fence_acquire`

<a id="gate-f6b18e6bbd638a46"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支，条件分支 (KernelConversionMode != ConversionMode::DirectConvert)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1586 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1586)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::tensormaps_init`

<a id="gate-66d041ee02d1b624"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支，条件分支 (KernelConversionMode != ConversionMode::DirectConvert)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1376 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1376)

<a id="gate-24cec1ba4cf8784c"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1389)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::tensormaps_replace_global_address`

<a id="gate-3f3b8a0bfcceb959"></a> 当 `条件分支 (TensormapUpdateShapesStridesForAandScale)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支，条件分支 (KernelConversionMode != ConversionMode::DirectConvert)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1414 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1414)

<a id="gate-8be26de601888922"></a> 当 `条件分支 (TensormapUpdateShapesStridesForAandScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支，条件分支 (KernelConversionMode != ConversionMode::DirectConvert)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1427)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::tensormaps_replace_global_tensor_properties`

<a id="gate-fbd3a520e5ac1712"></a> 当 `条件分支 (TensormapUpdateShapesStridesForAandScale)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支，条件分支 (KernelConversionMode != ConversionMode::DirectConvert)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1494)

<a id="gate-983f3f02a155f3f9"></a> 当 `条件分支 (TensormapUpdateShapesStridesForAandScale)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支，条件分支 (KernelConversionMode != ConversionMode::DirectConvert)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 1518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L1518)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `::to_underlying_arguments`

<a id="gate-4d231b2752c02145"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 522 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L522)

<a id="gate-314876d695a211e6"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L526)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_ · `CollectiveMmaArrayMixedInput`

<a id="gate-445dffc0732fca30"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L203)

<a id="gate-4bb8959ada4f210f"></a> `(size<0>(TileShape{}) % size<0>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L190)

<a id="gate-ae97be91413110a1"></a> `(size<1>(TileShape{}) % size<0>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L197)

<a id="gate-0ffebf17b5ca68f6"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L205)

<a id="gate-17306697f4aa7cc1"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L192)

<a id="gate-2af0cbf904249709"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L199)

<a id="gate-8e02b2b70ab849ae"></a> `DispatchPolicy::Stages` 最小为 `2`。 [flashinfer@0cb2bc9b 第 221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L221)

<a id="gate-636f1a1991bc28ca"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [flashinfer@0cb2bc9b 第 271 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L271)

<a id="gate-107913387f32e7ac"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L227)

<a id="gate-e1d5e93e0a93534f"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L230)

<a id="gate-2e2591ddd911be4f"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [flashinfer@0cb2bc9b 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L80)

<a id="gate-c20c5d537dadde37"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L188)

<a id="gate-5d5d44490a020a9d"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L195)

<a id="gate-551972a168ada8f9"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L202)

<a id="gate-53102f3f5c138eb7"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L236)

## sm90_mma_array_tma_gmma_ss_warpspecialized · `::mma`

<a id="gate-2385bfbf392aec72"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@e8ecfad7 第 523 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L523)

<a id="gate-ef59ab8cae055075"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [hpc-ops@383b07ad 第 523 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L523)

<a id="gate-c187970de49c3277"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@f3fde583 第 523 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L523)

<a id="gate-090f0136388242d1"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@df18f5e4 第 523 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L523)

<a id="gate-5cebf2a048022f06"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 517 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L517)

<a id="gate-2ba2f5282d6f115e"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 517 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L517)

<a id="gate-51f8ff0f0cba38e7"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 517 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L517)

<a id="gate-e658413d453bad04"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 517 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L517)

<a id="gate-2d552e781282fdf6"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 518 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L518)

<a id="gate-e818e7b575bb0bec"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 518 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L518)

<a id="gate-f983ac65f1ccdb86"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 518 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L518)

<a id="gate-66246c398ab65008"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 518 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L518)

<a id="gate-ad27792f914098c1"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 477 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L477)

<a id="gate-a8e76ee585fd9b07"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 477 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L477)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
