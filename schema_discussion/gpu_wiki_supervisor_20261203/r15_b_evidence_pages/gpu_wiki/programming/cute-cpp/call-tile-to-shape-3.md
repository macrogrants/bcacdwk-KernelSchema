# tile_to_shape · 调用时的参数与作用域（3）

将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0ce01998b0346d"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm120_mma_array_tma.hpp 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L145)

<a id="args-585d7c319cbb7d"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm120_mma_tma.hpp 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L140)

<a id="args-8f2f52893f3d06"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_ss.hpp 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L126)

<a id="args-6c60b26cad9a19"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t<is_A_mn_major`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L164)

<a id="args-b043ff1501268c"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::StagesA>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm120_sparse_mma_tma.hpp 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L171)

<a id="args-636220413e8b3c"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `append(LoadShapeB_NK{}, Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm100_mma_cpasync_warpspecialized.hpp 第 195 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L195)

<a id="args-a7297d6894ddf0"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShapeB{}), shape<2>(TileShapeB{}), Int<DispatchPolicy::StagesB>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm120_sparse_mma_tma.hpp 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L175)

<a id="args-1507433dced104"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}))`。 [sm70_mma_twostage.hpp 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L114)

<a id="args-b4d350be8b6524"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`。 [sm80_mma_multistage.hpp 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L117)

<a id="args-75482879858eea"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm120_mma_array_tma.hpp 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L149)

<a id="args-eff8631645f1d9"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm120_mma_tma.hpp 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L144)

<a id="args-4c31fc730bc7e9"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_ss.hpp 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L130)

<a id="args-0297d2caa93c20"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t<is_B_mn_major`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L171)

<a id="args-cf29f14335ae7c"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomE{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L168)

<a id="args-4540d222ac6772"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomE{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::StagesE>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm120_sparse_mma_tma.hpp 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L230)

<a id="args-8cad21029270af"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomScale{}`，目标形状为 `make_shape(shape<0>(ScaleTileShape{}), shape<1>(ScaleTileShape{}), Int<Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`NonVoidStrideScale>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 243 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L243)

<a id="args-49ba9e378e4d5f"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomScale{}`，目标形状为 `make_shape(shape<0>(ScaleTileShape{}), shape<1>(ScaleTileShape{}), Int<Stages>{})`，mode 顺序为 `cute::conditional_t< ::cutlass::gemm::detail::is_major<0`，`NonVoidStrideScale>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 238 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L238)

<a id="args-79b4df88be847c"></a> `CollectiveMmaArrayMixedInput`：原布局为 `SmemLayoutAtomScale{}`，目标形状为 `make_shape(shape<0>(ScaleTileShape{}), shape<1>(ScaleTileShape{}), Int<Stages>{})`，mode 顺序为 `cute::conditional_t<::cutlass::gemm::detail::is_major<0`，`NonVoidStrideScale>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L215)

<a id="args-161caf1c227dc0"></a> `CollectiveMmaGated`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t<::cutlass::gemm::detail::is_major<0`，`StrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L94)

<a id="args-f473821963c68e"></a> `CollectiveMmaGated`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t<::cutlass::gemm::detail::is_major<0`，`StrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L99)

<a id="args-f28cbe2b7f1c5c"></a> `CollectiveMmaInterleaved`：原布局为 `InternalSmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t<::cutlass::gemm::detail::is_major<0`，`InternalStrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L222)

<a id="args-a84a53a8a90e99"></a> `CollectiveMmaInterleaved`：原布局为 `InternalSmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t<::cutlass::gemm::detail::is_major<0`，`InternalStrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L247)

<a id="args-2b455d1f9b2818"></a> `CollectiveMmaInterleaved`：原布局为 `Layout_Interleave{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t<::cutlass::gemm::detail::is_major<0`，`InternalStrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L231)

<a id="args-449beb4efb8d78"></a> `CollectiveMmaInterleaved`：原布局为 `SmemLayoutAtomScale{}`，目标形状为 `make_shape(shape<0>(ScaleTileShape{}), shape<1>(ScaleTileShape{}), Int<Stages>{})`，mode 顺序为 `cute::conditional_t<::cutlass::gemm::detail::is_major<0`，`NonVoidStrideScale>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L254)

<a id="args-998087322165fb"></a> `CollectiveStoreTma`：原布局为 `SmemLayoutAtom{}`，目标形状为 `make_shape(SizeM{}, SizeN{}, Int<Stages>{})`，mode 顺序为 `cute::conditional_t<is_m_major_O`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [store_tma.hpp 第 101 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L101)

<a id="args-a61cc6eb5cc39a"></a> `DilationStride`：原布局为 `make_layout(layout_v)`，目标形状为 `size(cta_v_map)`。 [copy_traits_sm90_im2col.hpp 第 760 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L760)

<a id="args-670cb476e8bdb7"></a> `EpilogueMoeFusedFinalize`：原布局为 `SmemLayoutAtomD{}`，目标形状为 `EpilogueTile{}`。 [epilogue_moe_finalize.hpp 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L84)

<a id="args-06d7890f9efbe1"></a> `FP8AttentionKernelTraits`：原布局为 `SmemLayoutAtomK{}`，目标形状为 `make_shape(shape<1>(TileShape_QKD{}), shape<2>(TileShape_QKD{}), Int<NUM_STAGES>{})`。 [kernel_traits.cuh 第 218 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L218)

<a id="args-3e652817580f3d"></a> `FP8AttentionKernelTraits`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_QKD{})`。 [kernel_traits.cuh 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L231)

<a id="args-1260ef3a028f66"></a> `FP8AttentionKernelTraits`：原布局为 `SmemLayoutAtomQ{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_QKD{})`。 [kernel_traits.cuh 第 213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L213)

<a id="args-3405ca86294348"></a> `FP8CollectiveEpilogue`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_QKD{})`。 [epilogue.cuh 第 40 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L40)

<a id="args-4c80299d88a87a"></a> `FP8GemmConfig`：原布局为 `GMMA::Layout_MN_SW64_Atom<Tout>{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileM>{})`。 [config.h 第 57 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L57)

<a id="args-09d6829324f5a4"></a> `FP8GemmConfig`：原布局为 `SmemAtomA{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 53 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L53)

<a id="args-0a335648c55365"></a> `FP8GemmConfig`：原布局为 `SmemAtomB{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 55 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L55)

<a id="args-86a04052fa0417"></a> `FlashAttnBwdPostprocessConvertdQ`：原布局为 `SmemLayoutAtomdQ{}`，目标形状为 `TileShape_MK{}`。 [flash_bwd_postprocess_kernel.h 第 72 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L72)

<a id="args-63765dc0ad2804"></a> `FlashAttnFwdCombine`：原布局为 `SmemLayoutAtomLSE{}`，目标形状为 `Shape<Int<kMaxSplits>`，mode 顺序为 `Int<kBlockM>>{}`。 [flash_fwd_combine_kernel.h 第 101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L101)

<a id="args-85b976700a4745"></a> `Flash_bwd_kernel_traits`：原布局为 `SmemLayoutAtomKV{}`，目标形状为 `make_shape(Int<kBlockN>{}, Int<kHeadDim>{})`。 [kernel_traits.h 第 222 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L222)

<a id="args-16a6523944e658"></a> `Flash_bwd_kernel_traits`：原布局为 `SmemLayoutAtomPdS{}`，目标形状为 `make_shape(Int<kBlockM>{}, Int<kBlockN>{})`。 [kernel_traits.h 第 246 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L246)

<a id="args-5da4d9bfe0f17e"></a> `Flash_bwd_kernel_traits`：原布局为 `SmemLayoutAtomQdO{}`，目标形状为 `make_shape(Int<kBlockM>{}, Int<kHeadDim>{})`。 [kernel_traits.h 第 214 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L214)

<a id="args-32f595ada61103"></a> `Flash_bwd_kernel_traits`：原布局为 `SmemLayoutAtomdKV{}`，目标形状为 `make_shape(Int<kBlockN>{}, Int<kHeadDim>{})`。 [kernel_traits.h 第 263 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L263)

<a id="args-242ed8271cb46d"></a> `Flash_bwd_kernel_traits`：原布局为 `SmemLayoutAtomdQ{}`，目标形状为 `make_shape(Int<kBlockM>{}, Int<kHeadDim>{})`。 [kernel_traits.h 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L272)

<a id="args-fe8bcb69cb6e05"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomDS{}`，目标形状为 `make_shape(shape<0>(TileShape_MNK{}), shape<1>(TileShape_MNK{}), Int<kStages>{})`。 [traits.h 第 166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L166)

<a id="args-c066b2f83f38de"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomK{}`，目标形状为 `make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})`。 [traits.h 第 153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L153)

<a id="args-d7817adf754c0c"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `Shape<Int<kBlockM>`，mode 顺序为 `Int<kHeadDim>>{}`。 [kernel_traits.h 第 101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L101)

<a id="args-62a96316b8200f"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `make_shape(Int<kBlockMPerWG>{}, Int<kHeadDim>{})`，mode 顺序为 `Step<_1`，`_2>{}`。 [traits.h 第 220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L220)

<a id="args-a439fb6480e1fa"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `make_shape(Int<kStoreBlockM>{}, Int<kHeadDim>{})`，mode 顺序为 `Step<_1`，`_2>{}`。 [traits.h 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L217)

<a id="args-03265cfb369572"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomQ{}`，目标形状为 `Shape<Int<kBlockM>`，mode 顺序为 `Int<kHeadDim>>{}`。 [kernel_traits.h 第 84 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L84)

<a id="args-ccaad2db57bb02"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomQ{}`，目标形状为 `Shape<Int<kBlockN>`，mode 顺序为 `Int<kHeadDim>>{}`。 [kernel_traits.h 第 88 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L88)

<a id="args-4ab8357b9b92de"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomQ{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_MNK{})`。 [traits.h 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L151)

<a id="args-2b5fc93db2f434"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomVt{}`，目标形状为 `make_shape(shape<2>(TileShape_MNK{}), shape<1>(TileShape_MNK{}), Int<kStages>{})`。 [traits.h 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L161)

<a id="args-9265d2d50f4db5"></a> `Flash_fwd_kernel_traits`：原布局为 `SmemLayoutAtomV{}`，目标形状为 `make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})`。 [traits.h 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L157)

<a id="args-7e259cf7229115"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`：原布局为 `GMMA::Layout_K_INTER_Atom<Element>{}`，目标形状为 `flatten(make_shape(select<0, 1>(TileShapeQK{}), Int<StagesQK::value>{}))`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [mainloop_kda_fwd.hpp 第 320 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L320)

<a id="args-4e409e3df05ca1"></a> `FlatMainloopTmaWarpSpecializedKdaFwd`：原布局为 `SmemLayoutAlphaAtom{}`，目标形状为 `make_shape( shape<1>(TileShapeQK{}), shape<2>(TileShapeQK{}), Int<StagesAlpha::value>{})`。 [mainloop_kda_fwd.hpp 第 206 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L206)

<a id="args-49df4030c09073"></a> `FmhaBwdMainloopTmaWarpSpecialized`：原布局为 `GMMA::Layout_MN_INTER_Atom<Element>{}`，目标形状为 `make_shape(size<0>(SmemLayoutDS_0{}), size<1>(SmemLayoutDS_0{}), size<2>(SmemLayoutDS_0{}))`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L162)

<a id="args-09ba788d3b7642"></a> `FmhaBwdMainloopTmaWarpSpecialized`：原布局为 `SmemAtomDQ{}`，目标形状为 `make_shape(get<0>(TileShapeMD{}), get<1>(TileShapeMD{}), _2{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L153)

<a id="args-a98f9181abe4ca"></a> `Fused_Moe_Kernel_traits_sm80`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `cute::make_shape(cute::shape<0>(TileShape{}), cute::shape<2>(TileShape{}), cute::Int<Stages>{})`。 [fused_moe_kernel_traits.cuh 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L161)

<a id="args-81633d8c9d62fd"></a> `Fused_Moe_Kernel_traits_sm80`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `cute::make_shape(cute::shape<1>(TileShape{}), cute::shape<2>(TileShape{}), cute::Int<Stages>{})`。 [fused_moe_kernel_traits.cuh 第 164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L164)

<a id="args-96b052aa4a5436"></a> `Fused_Moe_Kernel_traits_sm80`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `cute::make_shape(cute::shape<0>(TileShape{}), cute::shape<1>(TileShape{}))`。 [fused_moe_kernel_traits.cuh 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L167)

<a id="args-a0cc0c4f557f71"></a> `GEngine`：原布局为 `make_layout(inv_smem_layout)`，目标形状为 `size<0>(stensor)`。 [copy_traits_sm90_tma.hpp 第 1414 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L1414)

<a id="args-5fb946945755ca"></a> `GroupGEMMBlockWiseFp8Config`：原布局为 `SLayoutWAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 131 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L131)

<a id="args-6d9c716d9bf9a5"></a> `GroupGEMMBlockWiseFp8Config`：原布局为 `SLayoutXAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L129)

<a id="args-5c43f9853f7c6e"></a> `GroupGEMMBlockWiseFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileN / kWarpgroupM>{}, Int<kTileM>{})`。 [config.h 第 139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L139)

<a id="args-b26d657e1b4d07"></a> `GroupGEMMBlockWiseFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileM>{})`。 [config.h 第 134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L134)

<a id="args-4746d8da7039ef"></a> `GroupGEMMFp8Config`：原布局为 `SLayoutWAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 83 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L83)

<a id="args-5306979564cf53"></a> `GroupGEMMFp8Config`：原布局为 `SLayoutXAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 81 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L81)

[返回tile_to_shape 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
