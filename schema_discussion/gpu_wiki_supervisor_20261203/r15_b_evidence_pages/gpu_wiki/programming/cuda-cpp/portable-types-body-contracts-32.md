# PORTABLE · 类型如何绑定到实现（32）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-a86d845e7a52da"></a> `RuntimeBlockwiseScaleConfig`。`Sm90BlockwiseScaleConfig` 通过 `Sm1xxBlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `SFVecSizeM`, `SFVecSizeN`, `SFVecSizeK`, `majorSFA == cute::GMMA::Major::MN ? UMMA::Major::MN : UMMA::Major::K`, `majorSFB == cute::GMMA::Major::MN ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L275)

<a id="body-a3862c24d4e083"></a> `RuntimeBlockwiseScaleConfig`。`Sm90BlockwiseScaleConfig` 通过 `Sm1xxBlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `SFVecSizeM`, `SFVecSizeN`, `SFVecSizeK`, `majorSFA == cute::GMMA::Major::MN ? UMMA::Major::MN : UMMA::Major::K`, `majorSFB == cute::GMMA::Major::MN ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L275)

<a id="body-935039a1091dad"></a> `SafeFP4`。`EpilogueSubTile` 通过 `conditional_t` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `\ ArchTag::kMinComputeCapability == 100 && IsFP4 && CTA_N_ == 256`, `\ cute::Shape<cute::_128, cute::_64>`, `cutlass::epilogue::collective::EpilogueTileAuto`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L390)

<a id="body-068b0e5c8a6075"></a> `SafeFP4`。`KernelScheduleSM103` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `\ Is2SM`, `\ cutlass::gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`, `\ cutlass::gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L460)

<a id="body-2a705b185d99a2"></a> `ScaleTraitsStruct`。`PackedType` 在编译时由 `cutlass` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L712)

<a id="body-c424aa5c4c9c78"></a> `ScanPolicyT`。策略类型 `ScanPolicyT` 随 `ChainedPolicyT::ActivePolicy` 的关联类型 `ScanPolicyT` 改变；本处没有额外固定该类型的位宽或取值。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_scan.cuh#L149)

<a id="body-9ec6313e71afd1"></a> `SharedStorage`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `platform::is_same<ElementAccumulator, float>::value`, `MatrixShape<2, 2>`, `MatrixShape<1, 4>`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L134)

<a id="body-cd7dac84fdb867"></a> `SharedStorage`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `platform::is_same<ElementAccumulator, float>::value`, `MatrixShape<2, 2>`, `MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L134)

<a id="body-5f4e0ef12c393a"></a> `SharedStorage`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `platform::is_same<ElementAccumulator, float>::value`, `MatrixShape<2, 2>`, `MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L134)

<a id="body-e45b35d8ffa3aa"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `Shape::kN + Policy::SmemPaddingA::kRow`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_base.h#L149)

<a id="body-7321c56c61e34e"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `Shape::kN + Policy::SmemPaddingA::kRow`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_base.h#L149)

<a id="body-b25c3510d1420b"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `Shape::kN + Policy::SmemPaddingA::kRow`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_base.h#L149)

<a id="body-bee36c69e47573"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy0::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy0::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L127)

<a id="body-fcc280a6064a94"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy0::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy0::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L127)

<a id="body-43a837f9add45f"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L140)

<a id="body-523335ea7d0a1c"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L147)

<a id="body-8a1581574fe57a"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L160)

<a id="body-0a60ce13da03a0"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L160)

<a id="body-d29281e03db90e"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L140)

<a id="body-24f69bdaa077a5"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L122)

<a id="body-20c271387c3e63"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L147)

<a id="body-1a366970109e84"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L160)

<a id="body-2d7656d659a2dd"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L161)

<a id="body-9eb90acfad5fa3"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L147)

<a id="body-c0d16bf8ce2ead"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L161)

<a id="body-fd4ecb3742ec44"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L161)

<a id="body-a906498a1d3b8c"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L120)

<a id="body-e1c2b280eb7f90"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L140)

<a id="body-7e3d61034e7340"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L135)

<a id="body-6561db39431432"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L113)

<a id="body-649711a4d1374a"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L113)

<a id="body-a88f9da2e638cd"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L120)

<a id="body-e1cd8c004e56db"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L135)

<a id="body-26621b8e7edf2c"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L113)

<a id="body-907cc8434dae9e"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L120)

<a id="body-f5501ea50ff6d3"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK / kSparse * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L158)

<a id="body-4879a2830d163e"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK / kSparse * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L158)

<a id="body-d4a41d26620685"></a> `SharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK / kSparse * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L158)

<a id="body-7de7be74e1ad24"></a> `SharedStorage`。`ShapeB0` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy0::SmemPaddingB::kRow`, `Shape::kN + Policy0::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L132)

<a id="body-4c5915eaa21ceb"></a> `SharedStorage`。`ShapeB0` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy0::SmemPaddingB::kRow`, `Shape::kN + Policy0::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L132)

<a id="body-07700bffbd7230"></a> `SharedStorage`。`ShapeB1` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy1::SmemPaddingB::kRow`, `Shape::kN + Policy1::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/threadblock/dual_mma_base.h#L135)

<a id="body-f61957042a7f07"></a> `SharedStorage`。`ShapeB1` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy1::SmemPaddingB::kRow`, `Shape::kN + Policy1::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/threadblock/dual_mma_base.h#L135)

<a id="body-9f33edfc490962"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::ThreadMapB::StorageShape::kStrided + Policy::SmemPaddingB::kRow`, `Policy::ThreadMapB::StorageShape::kContiguous + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_base.h#L153)

<a id="body-b4a4e1c409638b"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::ThreadMapB::StorageShape::kStrided + Policy::SmemPaddingB::kRow`, `Policy::ThreadMapB::StorageShape::kContiguous + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_base.h#L153)

<a id="body-0aae0c44525093"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::ThreadMapB::StorageShape::kStrided + Policy::SmemPaddingB::kRow`, `Policy::ThreadMapB::StorageShape::kContiguous + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_base.h#L153)

<a id="body-00aa166cca46a6"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L150)

<a id="body-f89eb10f667750"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L152)

<a id="body-1a6db72f529781"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L165)

<a id="body-9a76aa2afa67a0"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L165)

<a id="body-11f3ed5c121d5c"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L150)

<a id="body-aee93cc2cf7b9d"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L126)

<a id="body-9d9df277a21aa5"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L152)

<a id="body-2e6101926bbbd5"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L165)

<a id="body-7eeacfa7b3248a"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L171)

<a id="body-ee540247c55a3b"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L152)

<a id="body-94917b18937490"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L171)

<a id="body-0d6dfb00dd903a"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L171)

<a id="body-8de593136fa4dc"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L125)

<a id="body-bd11675baf7684"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L201)

<a id="body-bcf95bf71d1324"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L150)

<a id="body-f4e8b66b3c0b46"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L140)

<a id="body-2ee37f25a6d4c3"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L121)

<a id="body-2faac272501c0f"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L163)

<a id="body-27065a88a90d92"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L201)

<a id="body-f71bacb6ad1ff1"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L163)

<a id="body-ad0e22a4c1edb3"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L121)

<a id="body-8b17129328fb7a"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L163)

<a id="body-33d6a72bfa88c6"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L125)

<a id="body-7d3edfd57680b6"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L140)

<a id="body-34eaccdc1be145"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L121)

<a id="body-bdfd80c293771b"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L125)

<a id="body-4cb64482fbab78"></a> `SharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L201)

<a id="body-8cbcb5744211bd"></a> `SharedStorage`。`ShapeE` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM * 2 + Policy::SmemPaddingE::kRow`, `Shape::kK / kSparse / kElementsPerElementE / 2 * kStages + Policy::SmemPaddingE::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L168)

<a id="body-28b42b741fa5ec"></a> `SharedStorage`。`ShapeE` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM * 2 + Policy::SmemPaddingE::kRow`, `Shape::kK / kSparse / kElementsPerElementE / 2 * kStages + Policy::SmemPaddingE::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L168)

<a id="body-2c136549b487a1"></a> `SharedStorage`。`ShapeE` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM * 2 + Policy::SmemPaddingE::kRow`, `Shape::kK / kSparse / kElementsPerElementE / 2 * kStages + Policy::SmemPaddingE::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L168)

<a id="body-0d131e9ce68ddd"></a> `SharedStorage`。`ShapeGammaBeta` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1 + Policy::SmemPaddingA::kRow`, `2 * Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L145)

<a id="body-7c022014b8bb52"></a> `SharedStorage`。`ShapeGammaBeta` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1 + Policy::SmemPaddingA::kRow`, `2 * Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L145)

<a id="body-b341e0ac5a8647"></a> `SharedStorage`。`ShapeGammaBeta` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1 + Policy::SmemPaddingA::kRow`, `2 * Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L145)

<a id="body-160a3cdbf238d4"></a> `SharedStorage`。`ShapeZero` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `ScalebiasStages`, `BiasElementsPerStage`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_base.h#L132)

<a id="body-2be7702d4f3eb9"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `(Shape::kRow + Padding::kRow) * kFragmentsPerIteration`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base.h#L157)

<a id="body-bb9a04f1c5164c"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `(Shape::kRow + Padding::kRow) * kFragmentsPerIteration`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_base.h#L159)

<a id="body-2e9769288a87a7"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `(Shape::kRow + Padding::kRow) * kFragmentsPerIteration`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base.h#L163)

<a id="body-6c183813e53547"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `(Shape::kRow + Padding::kRow) * kFragmentsPerIteration`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue_base.h#L157)

<a id="body-3c9e017aa75726"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `(Shape::kRow + Padding::kRow) * kFragmentsPerIteration`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_base.h#L159)

<a id="body-d6f17de3093e22"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kRow + Padding::kRow`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L163)

<a id="body-026f8c3a4c7c8d"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kRow + Padding::kRow`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L163)

<a id="body-95417e7f01731c"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kRow + Padding::kRow`, `Shape::kColumn + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L163)

<a id="body-1efdf4db01b0e3"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kRow`, `Shape::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L151)

<a id="body-e398affe1e0085"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kRow`, `Shape::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L151)

<a id="body-58613fe1a6d1bf"></a> `SharedStorage`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kRow`, `Shape::kColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L151)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
