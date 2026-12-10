# tile_to_shape · 调用时的参数与作用域（5）

将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6de884f5b1ab49"></a> `Sm120BlockScaledABLoadConfig`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<kStages>{})`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [builder.cuh 第 376 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L376)

<a id="args-fd8bf906146795"></a> `Sm120BlockScaledR2GStoreConfig`：原布局为 `SmemAtomLayoutO{}`，目标形状为 `Shape<Int<kTileM>`，mode 顺序为 `Int<kSmemON>>{}`。 [builder.cuh 第 445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L445)

<a id="args-436f1bb4dc3649"></a> `Sm120BlockScaledSwapABR2GStoreConfig`：原布局为 `SmemAtomLayoutO{}`，目标形状为 `Shape<Int<kTileM>`，mode 顺序为 `Int<kTileN>>{}`。 [builder.cuh 第 504 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L504)

<a id="args-011da09896746d"></a> `Sm120BlockScaledSwapABTmaStoreConfig`：原布局为 `SmemLayoutAtomD{}`，目标形状为 `make_shape(Int<kEpiTileM>{}, Int<kEpiTileN>{}, Int<StagesD>{})`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [builder.cuh 第 474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L474)

<a id="args-46f3d83215bb75"></a> `Sm120BlockScaledTmaStoreConfig`：原布局为 `SmemLayoutAtomD{}`，目标形状为 `make_shape(Int<kEpiTileM>{}, Int<kEpiTileN>{}, Int<StagesD>{})`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [builder.cuh 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L415)

<a id="args-720367bd0973aa"></a> `Sm1xxBlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,K)`，mode 顺序为 `Step<_2`，`_1>{}`。 [sm100_blockscaled_layout.hpp 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L93)

<a id="args-21325ebaf01376"></a> `Sm1xxBlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,K,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L97)

<a id="args-38a95402ae2853"></a> `Sm1xxBlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(N,K)`，mode 顺序为 `Step<_2`，`_1>{}`。 [sm100_blockscaled_layout.hpp 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L108)

<a id="args-47ec551399dcbf"></a> `Sm1xxBlockScaledConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(N,K,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L112)

<a id="args-31ebf59b25a3a7"></a> `Sm1xxBlockScaledOutputConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,N,L)`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L226)

<a id="args-5a43c7345a8b57"></a> `Sm1xxBlockScaledOutputConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,N,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L223)

<a id="args-9215562c4168f4"></a> `Sm1xxBlockScaledTensorConfig`：原布局为 `SfAtom{}`，目标形状为 `make_shape(M,N,L)`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm100_blockscaled_layout.hpp 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L246)

<a id="args-1e71cd426c96ae"></a> `Sm90AuxAllReduce`：原布局为 `SmemLayoutAtom{}`，目标形状为 `SmemShapeTma{}`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1>`，`Step<_1`，`_2>>{}`。 [sm90_visitor_allreduce_tma_warpspecialized.hpp 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L49)

<a id="args-70c79df6ae9538"></a> `Sm90AuxAllReduce`：原布局为 `SmemLayoutTma{}`，目标形状为 `make_shape(size<0>(shape(EpilogueTile{})), size<1>(shape(EpilogueTile{})), Int<Stages>{})`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_visitor_allreduce_tma_warpspecialized.hpp 第 51 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L51)

<a id="args-00d6479e5566ea"></a> `Sm90AuxArrayLoad`：原布局为 `SmemLayoutAtom{}`，目标形状为 `SmemShapeTma{}`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1>`，`Step<_1`，`_2>>{}`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L628)

<a id="args-33b90fcca4c94e"></a> `Sm90AuxArrayLoad`：原布局为 `SmemLayoutTma{}`，目标形状为 `make_shape(size<0>(shape(EpilogueTile{})), size<1>(shape(EpilogueTile{})), Int<Stages>{})`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 631 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L631)

<a id="args-1dd092b5661c24"></a> `Sm90AuxArrayStore`：原布局为 `SmemLayoutAtom{}`，目标形状为 `SmemShapeTma{}`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1>`，`Step<_1`，`_2>>{}`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 521 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L521)

<a id="args-c40c6c6b250813"></a> `Sm90AuxArrayStore`：原布局为 `SmemLayoutTma{}`，目标形状为 `make_shape(size<0>(shape(EpilogueTile{})), size<1>(shape(EpilogueTile{})), Int<Stages>{})`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 524 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L524)

<a id="args-921d330360a080"></a> `Sm90AuxLoad`：原布局为 `SmemLayoutAtom{}`，目标形状为 `SmemShapeTma{}`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1>`，`Step<_1`，`_2>>{}`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L221)

<a id="args-871c7189a54876"></a> `Sm90AuxLoad`：原布局为 `SmemLayoutTma{}`，目标形状为 `make_shape(size<0>(shape(EpilogueTile{})), size<1>(shape(EpilogueTile{})), Int<Stages>{})`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L224)

<a id="args-6a52666aafbe4e"></a> `Sm90AuxStore`：原布局为 `SmemLayoutAtom{}`，目标形状为 `SmemShapeTma{}`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1>`，`Step<_1`，`_2>>{}`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L79)

<a id="args-bd0edccf83c0e1"></a> `Sm90AuxStore`：原布局为 `SmemLayoutTma{}`，目标形状为 `make_shape(size<0>(shape(EpilogueTile{})), size<1>(shape(EpilogueTile{})), Int<Stages>{})`，mode 顺序为 `cute::conditional_t<is_m_major`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L82)

<a id="args-f34ca29a1058af"></a> `Sm90ScatterPtrArray`：原布局为 `SmemLayoutAtom{}`，目标形状为 `SmemShape{}`。 [sm90_visitor_scatter.hpp 第 65 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L65)

<a id="args-5ca7a52ee7c601"></a> `Sm90SsdBuilder`：原布局为 `SmemLayoutAtomPartialY{}`，目标形状为 `make_shape(partial_m, partial_n, Int<StagesY>{})`。 [sm90_ssd_kernel_builder.hpp 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L101)

<a id="args-30c56ec24076e5"></a> `Sm90SsdBuilder`：原布局为 `SmemLayoutAtomY{}`，目标形状为 `make_shape(size<0>(EpilogueTile{}), size<1>(EpilogueTile{}), Int<StagesY>{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm90_ssd_kernel_builder.hpp 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L76)

<a id="args-ee1f248f922d12"></a> `Sm90SsdBuilder`：原布局为 `SmemLayoutAtomY{}`，目标形状为 `make_shape(size<0>(TileShape{}), size<1>(TileShape{}), Int<StagesX>{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm90_ssd_kernel_builder.hpp 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L83)

<a id="args-e97df02118f593"></a> `Sm90SsdBuilder`：原布局为 `SmemLayoutAtomZ{}`，目标形状为 `make_shape(size<0>(TileShape{}), size<1>(TileShape{}), Int<StagesZ>{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm90_ssd_kernel_builder.hpp 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L90)

<a id="args-50a42d19f47637"></a> `SmemSwizzle`：原布局为 `atom`，目标形状为 `make_shape(Int<ROWS>{}, Int<COLS>{})`。 [kernel_checkpointing_ssu_common.cuh 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L247)

<a id="args-74cc5f06833d9f"></a> `SmemSwizzle`：原布局为 `make_layout(make_shape(Int<S::ATOM_ROWS>{}, Int<S::ATOM_COLS>{}), make_stride(Int<S::ATOM_COLS>{}, _1{}))`，目标形状为 `make_shape(Int<ROWS>{}, Int<COLS>{})`。 [kernel_checkpointing_ssu_common.cuh 第 305 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L305)

<a id="args-a03757560e7e56"></a> `TensorStorage`：原布局为 `UMMA::Layout_K_SW64_Atom<ElementAcc>{}`，目标形状为 `make_shape(partial_m, partial_n, Int<2>{})`。 [sm90_ssd_epilogue.hpp 第 385 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L385)

<a id="args-31dee92fd55ef8"></a> `TiledMma`：原布局为 `smem_atom_layout_a`，目标形状为 `make_shape(shape<0>(gmem_a_layout), shape<1>(gmem_a_layout))`。 [cooperative_gemm_common.hpp 第 659 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L659)

<a id="args-a676ca472b3e1e"></a> `TiledMma`：原布局为 `smem_atom_layout_b`，目标形状为 `make_shape(shape<0>(gmem_b_layout), shape<1>(gmem_b_layout))`。 [cooperative_gemm_common.hpp 第 663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L663)

<a id="args-c10c31f1a6889f"></a> `TiledMma`：原布局为 `smem_atom_layout_c`，目标形状为 `make_shape(shape<0>(gmem_c_layout), shape<1>(gmem_c_layout))`。 [cooperative_gemm_common.hpp 第 667 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/cooperative_gemm_common.hpp#L667)

<a id="args-ac48fa449b794a"></a> `Traits`：原布局为 `GMMA::Layout_K_SW128_Atom<InputT>{}`，目标形状为 `Shape<Int<BLOCK_SIZE_M>`，mode 顺序为 `Int<HEAD_DIM_K>>{}`。 [traits.h 第 46 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L46)

<a id="args-ac4faf5738c786"></a> `Traits`：原布局为 `GMMA::Layout_K_SW128_Atom<InputT>{}`，目标形状为 `Shape<Int<BLOCK_SIZE_M>`，mode 顺序为 `Int<PAGE_BLOCK_SIZE>>{}`。 [traits.h 第 61 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L61)

<a id="args-987d66576daecd"></a> `Traits`：原布局为 `GMMA::Layout_K_SW128_Atom<InputT>{}`，目标形状为 `Shape<Int<PAGE_BLOCK_SIZE>`，mode 顺序为 `Int<HEAD_DIM_K>>{}`。 [traits.h 第 51 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L51)

<a id="args-e2fc5c9008f5da"></a> `TranposeTraits_64x64`：原布局为 `GMMA::Layout_K_SW64_Atom<Element>{}`，目标形状为 `TransposeShapeAtom_{}`。 [kernel_traits.cuh 第 75 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L75)

<a id="args-aa4bc4189778d7"></a> `TranposeTraits_64x64`：原布局为 `GMMA::Layout_K_SW64_Atom<TransElement>{}`，目标形状为 `TransposeShapeAtom_{}`。 [kernel_traits.cuh 第 63 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L63)

<a id="args-53f4b1cc0ad775"></a> `TranposeTraits_64x64`：原布局为 `SmemLayoutAtomVt{}`，目标形状为 `make_shape(get<2>(TileShape_QKD{}), get<1>(TileShape_QKD{}), Int<NUM_STAGES>{})`。 [kernel_traits.cuh 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L77)

<a id="args-37eb6df08a7df6"></a> `TranposeTraits_64x64`：原布局为 `SmemLayoutAtomV{}`，目标形状为 `make_shape(get<1>(TileShape_QKD{}), get<2>(TileShape_QKD{}), Int<NUM_STAGES>{})`。 [kernel_traits.cuh 第 64 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L64)

<a id="args-8bfb9c25f08e10"></a> `TrgShape`：原布局为 `Layout<Shape`，目标形状为 `Stride> const& block`，mode 顺序为 `TrgShape             const& trg_shape`，`ModeOrder            const& ord_shape = {}`。 [layout.hpp 第 1778 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1778)

<a id="args-7c7926f609b5fa"></a> `TypeQKV`：原布局为 `SmemLayoutAtomK`，目标形状为 `make_shape(Int<Page_Size>{}, Int<CTA_dH>{}, Int<NumPagePerCTATile>{}, Int<BMM1_DMA_Stage>{})`，mode 顺序为 `Step<_1`，`_3`，`_2`，`_4>{}`。 [tgv_gqa_paged.cuh 第 703 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L703)

<a id="args-e3b6300b0be865"></a> `TypeQKV`：原布局为 `SmemLayoutAtomP`，目标形状为 `shape_P`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [tgv_gqa.cuh 第 2007 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2007)

<a id="args-3301239f4da654"></a> `TypeQKV`：原布局为 `SmemLayoutAtomS`，目标形状为 `shape_S`，mode 顺序为 `Step<_1`，`_2`，`_3>{}`。 [tgv_gqa.cuh 第 2005 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2005)

<a id="args-ae8e522fb93396"></a> `TypeQKV`：原布局为 `SmemLayoutAtomV`，目标形状为 `make_shape(Int<CTA_dH>{}, Int<Page_Size>{}, Int<NumPagePerCTATile>{}, Int<BMM2_DMA_Stage>{})`。 [tgv_gqa_paged.cuh 第 713 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L713)

<a id="args-bce948c9cea5e3"></a> `VShape`：原布局为 `GMMA::Layout_MN_SW128_Atom<T>{}`，目标形状为 `make_shape(_128{},_64{})`。 [copy_traits_sm90_tma.hpp 第 1287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1287)

<a id="args-968b8a025882bf"></a> `VShape`：原布局为 `make_layout(layout_v)`，目标形状为 `size(cta_v_map)`。 [copy_traits_sm90_tma.hpp 第 1230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1230)

<a id="args-6f928feb5ffc1c"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：原布局为 `UMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<B_H*2>`，mode 顺序为 `Int<64>>{}`。 [phase1.cuh 第 420 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L420)

<a id="args-f5bab4a470cc38"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：原布局为 `UMMA::Layout_K_SW128_Atom<bf16>{}`，目标形状为 `Shape<Int<B_H/2>`，mode 顺序为 `Int<64>>{}`。 [phase1.cuh 第 499 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L499)

<a id="args-f39cb18db5eec4"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：原布局为 `UMMA::Layout_K_SW64_Atom<bf16>{}`，目标形状为 `Shape<Int<B_H*2>`，mode 顺序为 `Int<32>>{}`。 [phase1.cuh 第 429 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L429)

<a id="args-eff7c7e6392693"></a> `if defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`：原布局为 `LayoutAtomQuant{}`，目标形状为 `Layout<Shape<int`，mode 顺序为 `int`，`Int<1>>`，`StrideB>{}`。 [69_hopper_int4_fp8_grouped_gemm.cu 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L124)

<a id="args-f7dad49cbe0690"></a> `if defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`：原布局为 `LayoutAtomQuant{}`，目标形状为 `Layout<Shape<int`，mode 顺序为 `int`，`int>`，`StrideB>{}`。 [55_hopper_int4_fp8_gemm.cu 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L155)

<a id="args-1b5452f11e8752"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原布局为 `LayoutSwizzleAtomKV{}`，目标形状为 `LayoutQnope{}.shape()`。 [decode_mla_cute_sm80.cuh 第 68 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L68)

<a id="args-c67584f5799691"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原布局为 `LayoutSwizzleAtomKV{}`，目标形状为 `LayoutQpe{}.shape()`。 [decode_mla_cute_sm80.cuh 第 71 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L71)

<a id="args-883edda4d42840"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原布局为 `LayoutSwizzleAtomKV{}`，目标形状为 `Shape<Int<k_kv_tile_len>`，mode 顺序为 `Int<HEAD_DIM_CKV>`，`Int<k_smem_stages>>{}`。 [decode_mla_cute_sm80.cuh 第 69 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L69)

<a id="args-45321516f1d8a2"></a> `ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_`：原布局为 `LayoutSwizzleAtomKV{}`，目标形状为 `Shape<Int<k_kv_tile_len>`，mode 顺序为 `Int<HEAD_DIM_KPE>`，`Int<k_smem_stages>>{}`。 [decode_mla_cute_sm80.cuh 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L72)

[返回tile_to_shape 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
