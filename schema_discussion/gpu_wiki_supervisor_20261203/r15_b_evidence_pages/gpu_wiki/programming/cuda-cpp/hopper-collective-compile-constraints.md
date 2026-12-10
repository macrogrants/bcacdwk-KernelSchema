# HOPPER collective · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## builder · `CollectiveBuilder`

<a id="gate-8bda47de2f10f0e5"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L109)

<a id="gate-65f8df42e887940a"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L195)

<a id="gate-6b4abc74ad3bcde0"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L109)

<a id="gate-192efcfd091fc5d1"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L195)

<a id="gate-4ea73aa2d12f32b9"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L103)

<a id="gate-8221128fa6035c16"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@e8ecfad7 第 189 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L189)

<a id="gate-aadb9131015308df"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L103)

<a id="gate-050925594fd8c31b"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L189)

<a id="gate-b6ae68b7c1a6361d"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L100)

<a id="gate-a3cbb8c692757785"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L186)

<a id="gate-5d5e321127d26a85"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L100)

<a id="gate-e1d6b4f5e9b8c213"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L186)

<a id="gate-8c005c2f574f6485"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L99)

<a id="gate-72c6d58cb1636f5b"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L185)

<a id="gate-95a5e9d8c1f43bfb"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L99)

<a id="gate-1b12ea76e88bb67c"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 185 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L185)

## common · `::gemm_reset_zero_acc`

<a id="gate-a1c1f22aa19f35b5"></a> 当 `条件分支 (rA == 2 && rB == 2 && rC == 1)，前项的 else 分支` 生效时，同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [cutlass@e8ecfad7 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/common.hpp#L54)

## fmha_collective_bwd_tma_warpspecialized · `FmhaBwdMainloopTmaWarpSpecialized`

<a id="gate-7d6588edb5cbab2e"></a> `Stages::value` 最小为 `2 * NumMmaWarpGroups`。 [cutlass@e8ecfad7 第 69 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L69)

<a id="gate-4e2a3d034625910b"></a> `Stages::value` 最小为 `2 * NumMmaWarpGroups`。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L69)

<a id="gate-6dc1ac7e25ebdd8b"></a> `StagesQ::value` 最小为 `2`。 [cutlass@e8ecfad7 第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L68)

<a id="gate-2406e842e80534f6"></a> `StagesQ::value` 最小为 `2`。 [cutlass@f3fde583 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L68)

<a id="gate-45ecfe1031da0b96"></a> `size(TiledMmaNM{})` 必须等于 `size(TiledMmaMD{})`。 [cutlass@e8ecfad7 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L303)

<a id="gate-28d028c8c1595c8d"></a> `size(TiledMmaNM{})` 必须等于 `size(TiledMmaMD{})`。 [cutlass@f3fde583 第 303 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L303)

<a id="gate-54f3460812ed0dd3"></a> `size(TiledMmaNM{})` 必须等于 `size(TiledMmaND{})`。 [cutlass@e8ecfad7 第 302 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L302)

<a id="gate-d41db13e2c0779a2"></a> `size(TiledMmaNM{})` 必须等于 `size(TiledMmaND{})`。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L302)

## fmha_collective_softmax · `CollectiveSoftmax::step`

<a id="gate-8d782e6e2ab36259"></a> `acc_qk_mn 的 mode 0 长度` 必须等于 `acc_pv_mn 的 mode 0 长度`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L218)

<a id="gate-0a85bdda10082b36"></a> `acc_qk_mn 的 mode 0 长度` 必须等于 `acc_pv_mn 的 mode 0 长度`。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L218)

## fmha_collective_softmax · `CollectiveSoftmax::step_interleave_begin`

<a id="gate-20b5d92e915edc61"></a> `acc_qk_mn 的 mode 0 长度` 必须等于 `acc_pv_mn 的 mode 0 长度`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L147)

<a id="gate-1a6efad95384f94c"></a> `acc_qk_mn 的 mode 0 长度` 必须等于 `acc_pv_mn 的 mode 0 长度`。 [cutlass@f3fde583 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L147)

## fmha_collective_tma · `FmhaMainloopTma`

<a id="gate-9214c565fbe9e36c"></a> `size(typename CollectiveMmaQK::TiledMma{})` 必须等于 `size(typename CollectiveMmaPV::TiledMma{})`。 [cutlass@e8ecfad7 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L170)

<a id="gate-9cf51d23372b6b8c"></a> `size(typename CollectiveMmaQK::TiledMma{})` 必须等于 `size(typename CollectiveMmaPV::TiledMma{})`。 [cutlass@f3fde583 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L170)

## fmha_collective_tma · `FmhaMainloopTma::compute`

<a id="gate-75c6403fb2e98d1a"></a> `decltype(layout_qk_input 的 mode 1 长度` 必须等于 `_1{})::value`。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L410)

<a id="gate-50958cb7853bea2c"></a> `decltype(layout_qk_input 的 mode 1 长度` 必须等于 `_1{})::value`。 [cutlass@e8ecfad7 第 483 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L483)

<a id="gate-0d8f75e897f9274e"></a> `decltype(layout_qk_input 的 mode 1 长度` 必须等于 `_1{})::value`。 [cutlass@f3fde583 第 410 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L410)

<a id="gate-f476008917c33297"></a> `decltype(layout_qk_input 的 mode 1 长度` 必须等于 `_1{})::value`。 [cutlass@f3fde583 第 483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L483)

## fmha_collective_tma_warpspecialized · `FmhaMainloopTmaWarpSpecialized`

<a id="gate-7bf8033473ecda87"></a> `Stages::value` 最小为 `2`。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L82)

<a id="gate-be6cdf16a3fc95b7"></a> `Stages::value` 最小为 `2`。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L82)

<a id="gate-c401a143f837ab8a"></a> `StagesQ::value` 最小为 `NumMmaWarpGroups`。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L81)

<a id="gate-38022135fdca73eb"></a> `StagesQ::value` 最小为 `NumMmaWarpGroups`。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L81)

<a id="gate-02ca2990df26b290"></a> `size(typename CollectiveMmaQK::TiledMma{})` 必须等于 `size(typename CollectiveMmaPV::TiledMma{})`。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L186)

<a id="gate-811ccd32bfe9f703"></a> `size(typename CollectiveMmaQK::TiledMma{})` 必须等于 `size(typename CollectiveMmaPV::TiledMma{})`。 [cutlass@f3fde583 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L186)

## fmha_common · `::gemm_reset_zero_acc`

<a id="gate-6f96b6a360df5af5"></a> 当 `条件分支 (rA == 2 && rB == 2 && rC == 1)，前项的 else 分支` 生效时，同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [cutlass@e8ecfad7 第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_common.hpp#L53)

<a id="gate-4016c44e4c97def2"></a> 当 `条件分支 (rA == 2 && rB == 2 && rC == 1)，前项的 else 分支` 生效时，同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [cutlass@f3fde583 第 53 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_common.hpp#L53)

[返回HOPPER collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
