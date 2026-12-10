# make_tiled_mma · 调用时的参数与作用域（2）

用给定 atom、布局及可选排列建立 warp/warpgroup 到 MMA tile 的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7c63fdd4d69911"></a> `ClusterShape_MNK`：atom为 `cute::SM100_MMA_TF32_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`ANeg`，`BNeg>{}`。 [sm100_common.inl 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L502)

<a id="args-e441555aeddbef"></a> `ClusterShape_MNK`：atom为 `cute::SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SFVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm103_blockscaled_umma_builder.inl 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L145)

<a id="args-c43f64ec9618ca"></a> `ClusterShape_MNK`：atom为 `cute::SM103::SM103_MXF4_ULTRA_SS_VS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`ElementSF`，`M`，`N`，`SFVectorSize`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm103_blockscaled_umma_builder.inl 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L113)

<a id="args-5747d83cf7908a"></a> `CollectiveBuilder`：atom为 `cute::GMMA::rs_op_selector< ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder.inl 第 918 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L918)

<a id="args-65a417419bd783"></a> `CollectiveBuilder`：atom为 `cute::GMMA::rs_op_selector< ElementMma`，线程布局为 `ElementMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`TiledMmaGmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder.inl 第 437 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L437)

<a id="args-19bd5be980b906"></a> `CollectiveBuilder`：atom为 `cute::GMMA::rs_op_selector< MmaElementA`，线程布局为 `MmaElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder.inl 第 313 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L313)

<a id="args-cfe4427d2ad7f6"></a> `CollectiveBuilder`：atom为 `cute::GMMA::rs_op_selector< RealElementAMma`，线程布局为 `RealElementBMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder.inl 第 441 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L441)

<a id="args-3d28c680dc05b6"></a> `CollectiveBuilder`：atom为 `cute::GMMA::ss_op_selector< ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder.inl 第 572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L572)

<a id="args-14fefbd4250389"></a> `CollectiveBuilder`：atom为 `cute::GMMA::ss_op_selector< ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`。 [sm90_gmma_builder.inl 第 665 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L665)

<a id="args-3d929b5674598f"></a> `CollectiveBuilder`：atom为 `cute::GMMA::ss_op_selector< ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder.inl 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L137)

<a id="args-46d53f68144cc0"></a> `CollectiveBuilder`：atom为 `cute::GMMA::ss_op_selector< MmaElementA`，线程布局为 `MmaElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`。 [sm90_gmma_builder.inl 第 626 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L626)

<a id="args-9c6bc9b1497bb1"></a> `CollectiveBuilder`：atom为 `cute::GMMA::ss_op_selector< MmaElementA`，线程布局为 `MmaElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder.inl 第 215 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L215)

<a id="args-c9a42e7ccc64fd"></a> `CollectiveBuilder`：atom为 `cute::GMMA::ss_op_selector_sparse< ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_sparse_gmma_builder.inl 第 239 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L239)

<a id="args-e5491a69109033"></a> `CollectiveBuilder`：atom为 `cute::GMMA::ss_op_selector_sparse< ElementAMmaRaw`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_sparse_gmma_builder.inl 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L139)

<a id="args-fc5cd67a933575"></a> `CollectiveBuilder`：atom为 `cute::rr_blockscaled_op_selector_sm120<ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`ElementSF`，`SFVectorSize`，`UseMxf8f6f4 >()`，`AtomLayoutMNK{}`，`Tile<PermTileM`，`PermTileN`，`PermTileK>{}`。 [sm120_blockscaled_mma_builder.inl 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L136)

<a id="args-1705db2ae93109"></a> `CollectiveBuilder`：atom为 `cute::rr_blockscaled_sparse_op_selector_sm120<ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`ElementSF`，`SFVectorSize`，`UseMxf8f6f4>()`，`AtomLayoutMNK{}`，`Tile<PermTileM`，`PermTileN`，`PermTileK>{}`。 [sm120_blockscaled_sparse_mma_builder.inl 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L213)

<a id="args-c6f64f5eacee14"></a> `CollectiveBuilder`：atom为 `cute::rr_op_selector_sm120<ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator>()`，`AtomLayoutMNK{}`，`Tile<PermTileM`，`PermTileN`，`_32>{}`。 [sm120_mma_builder.inl 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L107)

<a id="args-cab8b97a139366"></a> `CollectiveBuilder`：atom为 `cute::rr_sparse_op_selector_sm120<ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator>()`，`AtomLayoutMNK{}`，`Tile<PermTileM`，`PermTileN`，`_64>{}`。 [sm120_sparse_mma_builder.inl 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L185)

<a id="args-7b414c55451759"></a> `CollectiveBuilderGated`：atom为 `cute::GMMA::ss_op_selector<ElementA`，线程布局为 `ElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder_gated.inl 第 200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L200)

<a id="args-1c9a918de76cef"></a> `CollectiveBuilderGated`：atom为 `cute::GMMA::ss_op_selector<MmaElementA`，线程布局为 `MmaElementB`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GmmaMajorA`，`GmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder_gated.inl 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L112)

<a id="args-d2bd33a7056382"></a> `CollectiveBuilderInterleaved`：atom为 `cute::GMMA::rs_op_selector<ElementMma`，线程布局为 `ElementMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`TiledMmaGmmaMajorB>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder_interleaved.inl 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L105)

<a id="args-189421c254e5ec"></a> `CollectiveBuilderMixedInput`：atom为 `cute::GMMA::rs_op_selector<RealElementAMma`，线程布局为 `RealElementBMma`，排列为 `ElementAccumulator`，`TileShape_MNK`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutMNK{}`。 [sm90_gmma_builder_mixed_input.inl 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L155)

<a id="args-6b78f6564ec14a"></a> `CollectiveInverse`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`Shape<_16`，`_16`，`_32>{}`。 [collective_inverse.hpp 第 1046 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1046)

<a id="args-1412d03d8f9dee"></a> `CollectiveInverse`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`Shape<_16`，`_32`，`_16>{}`。 [collective_inverse.hpp 第 1047 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L1047)

<a id="args-b7b429118c5522"></a> `CollectiveInverse`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`Shape<_16`，`_8`，`_8>{}`。 [collective_inverse.hpp 第 876 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L876)

<a id="args-6afd406c70bfa9"></a> `CollectiveInverse`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`TileShape{}`。 [collective_inverse.hpp 第 963 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L963)

<a id="args-3cb5e4f57d9777"></a> `CollectiveInverseTF32`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`Shape<_16`，`_16`，`_32>{}`。 [collective_inverse.hpp 第 609 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L609)

<a id="args-95c2cc855e7613"></a> `CollectiveInverseTF32`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`Shape<_16`，`_32`，`_16>{}`。 [collective_inverse.hpp 第 610 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L610)

<a id="args-60bfdb2b21e1cd"></a> `CollectiveInverseTF32`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`Shape<_16`，`_8`，`_8>{}`。 [collective_inverse.hpp 第 362 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L362)

<a id="args-86bc6674e5179b"></a> `CollectiveInverseTF32`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_1`，排列为 `_1>>{}`，`TileShape{}`。 [collective_inverse.hpp 第 488 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/collective_inverse.hpp#L488)

<a id="args-47b0b5d4fdb284"></a> `CollectiveMainloopBwdSm90`：atom为 `cute::GMMA::rs_op_selector<Element`，线程布局为 `Element`，排列为 `ElementAccum`，`TileShapeAtomSdP>()`，`AtomLayoutSdP{}`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 96 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L96)

<a id="args-24b61514d2d359"></a> `CollectiveMainloopBwdSm90`：atom为 `cute::GMMA::ss_op_selector<Element`，线程布局为 `Element`，排列为 `ElementAccum`，`TileShapeAtomSdP>()`，`AtomLayoutSdP{}`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 92 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L92)

<a id="args-5a54c6e72536a9"></a> `CollectiveMainloopFwdSm90`：atom为 `cute::GMMA::rs_op_selector<Element`，线程布局为 `Element`，排列为 `ElementAccum`，`TileShape_MNK_PV`，`GMMA::Major::K`，`MmaMajorV>()`，`AtomLayoutPV{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 115 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L115)

<a id="args-cbbda45eea9a19"></a> `CollectiveMainloopFwdSm90`：atom为 `cute::GMMA::ss_op_selector<Element`，线程布局为 `Element`，排列为 `ElementAccum`，`TileShape_MNK_QV>()`，`AtomLayoutQK{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 111 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L111)

<a id="args-bef8f7b08b9a1f"></a> `CollectiveMainloopFwdSm90`：atom为 `std::conditional_t< !MmaPV_is_RS`，线程布局为 `decltype(cute::GMMA::ss_op_selector<Element, Element, ElementAccum, TileShape_MNK_PV, GMMA::Major::K, MmaMajorV>())`，排列为 `decltype(cute::GMMA::rs_op_selector<Element, Element, ElementAccum, TileShape_MNK_PV, GMMA::Major::K, MmaMajorV>()) >{}`，`AtomLayoutPV{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 102 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L102)

<a id="args-8c240fd2f50979"></a> `CollectiveMainloopFwdSm90`：atom为 `std::conditional_t< !MmaQK_is_RS`，线程布局为 `decltype(cute::GMMA::ss_op_selector<Element, Element, ElementAccum, TileShape_MNK>())`，排列为 `decltype(cute::GMMA::rs_op_selector<Element, Element, ElementAccum, TileShape_MNK>()) >{}`，`AtomLayoutQK{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 90 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L90)

<a id="args-9e3930d94c1925"></a> `ExampleRunner`：atom为 `cute::GMMA::ss_op_selector< ElementA`，线程布局为 `ElementB`，排列为 `ElementAcc`，`TileShape`，`GmmaMajorA`，`GmmaMajorB>()`。 [50_hopper_gemm_with_epilogue_swizzle.cu 第 438 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L438)

<a id="args-aa33d4971635af"></a> `FP8AttentionKernelTraits`：atom为 `cute::GMMA::rs_op_selector<DTypeKV`，线程布局为 `DTypeKV`，排列为 `/*ElementAccum=*/float`，`decltype(select<0, 2, 1>(TileShape_QKD{}))`，`GMMA::Major::K`，`GMMA::Major::K>()`，`AtomLayoutQKD{}`。 [kernel_traits.cuh 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L202)

<a id="args-c6fac07b96f05d"></a> `FP8AttentionKernelTraits`：atom为 `cute::GMMA::ss_op_selector<DTypeQ`，线程布局为 `DTypeKV`，排列为 `DTypeQKAccum`，`TileShape_QKD>()`，`AtomLayoutQKD{}`。 [kernel_traits.cuh 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L198)

<a id="args-1b4e5f30768020"></a> `FP8GemmConfig`：atom为 `mma_selector<kTileM_>()`，线程布局为 `WarpGroupLayout{}`。 [config.h 第 45 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L45)

<a id="args-42d57c6fb3a745"></a> `Flash_fwd_kernel_traits`：atom为 `cute::SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}`，线程布局为 `AtomLayoutMNK_Full{}`，排列为 `Tile<Int<kBlockM>`，`PermTileN`，`PermTileK>{}`。 [traits.h 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L126)

<a id="args-3c18f1546ab23e"></a> `Flash_fwd_kernel_traits`：atom为 `cute::SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}`，线程布局为 `AtomLayoutMNK_Full{}`，排列为 `Tile<Int<kBlockM>`，`_32`，`PermTileK>{}`。 [traits.h 第 130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L130)

<a id="args-3ad81c689d5557"></a> `Flash_fwd_kernel_traits`：atom为 `cute::SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}`，线程布局为 `AtomLayoutMNK_Store{}`，排列为 `Tile<Int<kStoreBlockM>`，`_32`，`PermTileK>{}`。 [traits.h 第 133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L133)

<a id="args-6f96af983ff783"></a> `Flash_fwd_kernel_traits`：atom为 `cute::SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}`，线程布局为 `AtomLayoutMNK{}`，排列为 `Tile<PermTileM`，`PermTileN`，`PermTileK>{}`。 [traits.h 第 118 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L118)

<a id="args-43d10fc3e39b6f"></a> `Flash_fwd_kernel_traits`：atom为 `cute::SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}`，线程布局为 `AtomLayoutMNK{}`，排列为 `Tile<PermTileM`，`_32`，`PermTileK>{}`。 [traits.h 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L122)

<a id="args-651d8058fb14b6"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`：atom为 `decltype(cute::GMMA::rs_op_selector<Element, Element, ElementAccumulatorQK, TileShapeQK>()){}`，线程布局为 `AtomLayoutQK{}`。 [mainloop_kda_fwd.hpp 第 182 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L182)

<a id="args-76e47ad9094b65"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`：atom为 `decltype(cute::GMMA::rs_op_selector<Element, Element, ElementAccumulatorQK, TileShapeQK_Quar>()){}`，线程布局为 `AtomLayoutQK{}`。 [mainloop_kda_fwd.hpp 第 185 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L185)

<a id="args-0574a21c520b5a"></a> `GroupGEMMBlockWiseFp8Config`：atom为 `mma_selector<kTileM>()`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 158 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L158)

<a id="args-d8bc8fbc4d099b"></a> `GroupGEMMFp8Config`：atom为 `mma_selector<kTileM>()`，线程布局为 `WarpgroupLayout{}`。 [config.h 第 100 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L100)

<a id="args-865360f393dfee"></a> `KdaChunkFwdIntraMainloopSm100`：atom为 `SM100_MMA_TF32_TS_MASK02<ku::tf32`，线程布局为 `ku::tf32`，排列为 `float`，`TileT`，`SubTileT`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 133 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L133)

<a id="args-aef1d1cff907e6"></a> `KdaChunkFwdIntraMainloopSm100`：atom为 `SM100_MMA_TF32_TS_MASK02<ku::tf32`，线程布局为 `ku::tf32`，排列为 `float`，`TileT`，`SubTileT * 2`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 139 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L139)

<a id="args-2b6c4c205f85ff"></a> `KdaChunkFwdIntraMainloopSm100`：atom为 `SM100_MMA_TF32_TS_MASK02<ku::tf32`，线程布局为 `ku::tf32`，排列为 `float`，`TileT`，`SubTileT * 3`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 145 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L145)

<a id="args-cf25c1e643b99d"></a> `KdaChunkFwdIntraMainloopSm100`：atom为 `SM100_MMA_TF32_TS_MASK13<ku::tf32`，线程布局为 `ku::tf32`，排列为 `float`，`TileT`，`SubTileT`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 136 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L136)

<a id="args-68376709f26285"></a> `KdaChunkFwdIntraMainloopSm100`：atom为 `SM100_MMA_TF32_TS_MASK13<ku::tf32`，线程布局为 `ku::tf32`，排列为 `float`，`TileT`，`SubTileT * 2`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 142 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L142)

<a id="args-8659ecae2baa6c"></a> `KdaChunkFwdIntraMainloopSm100`：atom为 `SM100_MMA_TF32_TS_MASK13<ku::tf32`，线程布局为 `ku::tf32`，排列为 `float`，`TileT`，`SubTileT * 3`，`UMMA::Major::K`，`UMMA::Major::K>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 148 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L148)

<a id="args-02ee9a316741fd"></a> `KdaChunkFwdRecompWUMainloopSm100`：atom为 `MMA{}`，线程布局为 `Layout<Shape<_4`，排列为 `_1`，`_1>>{}`，`TileShape_S2R{}`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 150 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L150)

<a id="args-138d756de41122"></a> `KdaChunkFwdRecompWUMainloopSm100`：atom为 `SM100_MMA_F16BF16_SS<bf16`，线程布局为 `bf16`，排列为 `float`，`TileT`，`TileK`，`UMMA::Major::K`，`UMMA::Major::MN>{}`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 94 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L94)

<a id="args-4306653da1d60c"></a> `KernelScheduleType`：atom为 `cute::MMA_Traits< cute::SM100_MMA_F8F6F4_SS`，线程布局为 `ElementAMma`，排列为 `ElementBMma`，`ElementAccumulator`，`cute::C<M>`，`cute::C<N>`，`cute::integral_constant<UMMA::Major`，`UmmaMajorA>`，`cute::integral_constant<UMMA::Major`，`UmmaMajorB>`，`cute::integral_constant<UMMA::ScaleIn`，`cute::UMMA::ScaleIn::One>`，`cute::integral_constant<UMMA::ScaleIn`，`cute::UMMA::ScaleIn::One>>{}`。 [sm100_common.inl 第 741 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L741)

<a id="args-ed0a7f03bab127"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_SS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 503 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L503)

<a id="args-c66e323fa798b5"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 755 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L755)

<a id="args-aac8a78eb745d5"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F16BF16_2x1SM_TS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 499 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L499)

<a id="args-255be1ddae143d"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F16BF16_SS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 733 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L733)

<a id="args-ed6d173e31d6c9"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F16BF16_SS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 517 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L517)

<a id="args-54f92b47571945"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F16BF16_TS<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB>{}`。 [sm100_common.inl 第 723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L723)

<a id="args-619f47a3a17679"></a> `KernelScheduleType`：atom为 `cute::SM100_MMA_F16BF16_TS_SCALED<ElementAMma`，线程布局为 `ElementBMma`，排列为 `ElementAccumulator`，`M`，`N`，`UmmaMajorA`，`UmmaMajorB`，`Scale>{}`。 [sm100_common.inl 第 513 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L513)

[返回make_tiled_mma 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
