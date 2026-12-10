# tile_to_shape · 调用时的参数与作用域（2）

将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0079e559daf50b"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutVAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})`。 [config.h 第 248 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L248)

<a id="args-5a9c67b6fe4639"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutVTAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage * kWarpgroupM>{})`。 [config.h 第 250 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L250)

<a id="args-27d6e31e3e1cc1"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM / kWarpgroupM>{}, Int<kTileV>{})`。 [config.h 第 265 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L265)

<a id="args-31251efb5e4ba6"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileV>{})`。 [config.h 第 253 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L253)

<a id="args-37e3e90423a60e"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutKAtom{}`，目标形状为 `make_shape(Int<kBlockSize>{}, Int<kTileK>{})`。 [config.h 第 189 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L189)

<a id="args-257c4d1bcb8d5c"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutKAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 178 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L178)

<a id="args-8a2ff95fc5b5e7"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutQAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{})`。 [config.h 第 177 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L177)

<a id="args-5f9110a5c6d09e"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutVAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kBlockSize>{})`。 [config.h 第 191 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L191)

<a id="args-a0781a280a10c9"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutVAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})`。 [config.h 第 180 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L180)

<a id="args-e21b64d5ec523e"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutVTAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage * kWarpgroupM>{})`。 [config.h 第 182 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L182)

<a id="args-189899eb86815d"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM / kWarpgroupM>{}, Int<kTileV>{})`。 [config.h 第 192 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L192)

<a id="args-51528ca4890496"></a> `AttentionKVCachePrefillQTokenKVTensorFp8Config`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileV>{})`。 [config.h 第 185 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L185)

<a id="args-a96d10812cf2b6"></a> `AttentionKernelTraits`：原布局为 `SmemLayoutAtomK{}`，目标形状为 `make_shape(shape<1>(TileShape_QKD{}), shape<2>(TileShape_QKD{}), Int<NUM_STAGES>{})`。 [kernel_traits.cuh 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L92)

<a id="args-4b81ea55379462"></a> `AttentionKernelTraits`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `select<0`，mode 顺序为 `1>(TileShape_PDV{})`。 [kernel_traits.cuh 第 112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L112)

<a id="args-8a3a4ff6ddd4d4"></a> `AttentionKernelTraits`：原布局为 `SmemLayoutAtomQ{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_QKD{})`。 [kernel_traits.cuh 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L87)

<a id="args-200c9fafdb7ba3"></a> `AttentionKernelTraits`：原布局为 `SmemLayoutAtomV{}`，目标形状为 `make_shape(get<2>(TileShape_PDV{}), get<1>(TileShape_PDV{}), Int<NUM_STAGES>{})`。 [kernel_traits.cuh 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L99)

<a id="args-600bba2d264d31"></a> `AttentionPrefillConfig`：原布局为 `SLayoutKAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 65 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L65)

<a id="args-22c270728e239f"></a> `AttentionPrefillConfig`：原布局为 `SLayoutQAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{})`。 [config.h 第 64 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L64)

<a id="args-79c6454ad12870"></a> `AttentionPrefillConfig`：原布局为 `SLayoutVAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})`。 [config.h 第 67 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L67)

<a id="args-7c64714586c9f3"></a> `AttentionPrefillConfig`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM / kWarpgroupM>{}, Int<kTileV>{})`。 [config.h 第 71 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L71)

<a id="args-0845151e5dd7db"></a> `AttentionPrefillConfig`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileV>{})`。 [config.h 第 70 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L70)

<a id="args-935df2f5ae00ed"></a> `CollectiveBuilder`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<PipelineStages>{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm90_gmma_builder.inl 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L156)

<a id="args-08ec9ac5e4031e"></a> `CollectiveBuilder`：原布局为 `SmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<PipelineStages>{})`，mode 顺序为 `Step<_2`，`_1`，`_3>{}`。 [sm90_gmma_builder.inl 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L160)

<a id="args-9ee10cd54fe5a0"></a> `CollectiveEpilogue`：原布局为 `SmemLayoutAtomC{}`，目标形状为 `make_shape(size<0>(EpilogueTile{}), size<1>(EpilogueTile{}), Int<StagesC>{})`，mode 顺序为 `cute::conditional_t<is_m_major_C`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L161)

<a id="args-8935518f920dc7"></a> `CollectiveEpilogue`：原布局为 `SmemLayoutAtomC{}`，目标形状为 `make_shape(size<0>(shape(EpilogueTile{})), size<1>(shape(EpilogueTile{})), Int<StagesC>{})`，mode 顺序为 `cute::conditional_t<is_m_major_C`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L139)

<a id="args-01becefa9992f0"></a> `CollectiveEpilogue`：原布局为 `SmemLayoutAtomC{}`，目标形状为 `product_each(shape(EpilogueTile{}))`，mode 顺序为 `cute::conditional_t<is_m_major_C`，`Step<_2`，`_1>`，`Step<_1`，`_2>>{}`。 [sm100_epilogue_tma_warpspecialized.hpp 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L151)

<a id="args-9e906d39d41c13"></a> `CollectiveEpilogue`：原布局为 `SmemLayoutAtomD{}`，目标形状为 `make_shape(size<0>(EpilogueTile{}), size<1>(EpilogueTile{}), Int<ReuseSmemC ? StagesC : StagesD>{})`，mode 顺序为 `cute::conditional_t<is_m_major_D`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L165)

<a id="args-f4376b1d5d3ab0"></a> `CollectiveEpilogue`：原布局为 `SmemLayoutAtomD{}`，目标形状为 `make_shape(size<0>(shape(EpilogueTile{})), size<1>(shape(EpilogueTile{})), Int<ReuseSmemC ? StagesC : StagesD>{})`，mode 顺序为 `cute::conditional_t<is_m_major_D`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L143)

<a id="args-2446ec19910048"></a> `CollectiveEpilogue`：原布局为 `SmemLayoutAtomD{}`，目标形状为 `product_each(shape(EpilogueTile{}))`，mode 顺序为 `cute::conditional_t<is_m_major_D`，`Step<_2`，`_1>`，`Step<_1`，`_2>>{}`。 [sm100_epilogue_tma_warpspecialized.hpp 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L153)

<a id="args-5b0b4fe459bcde"></a> `CollectiveEpilogue`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `select<0`，mode 顺序为 `1>(TileShape_PDV{})`。 [epilogue.cuh 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L83)

<a id="args-30bdacd8da500b"></a> `CollectiveEpilogueBwd`：原布局为 `SmemLayoutAtomdKVTMA{}`，目标形状为 `select<1`，mode 顺序为 `2>(TileShape_MNK{})`。 [epilogue_bwd.hpp 第 53 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L53)

<a id="args-81fffe7c0b79f8"></a> `CollectiveEpilogueBwd`：原布局为 `SmemLayoutAtomdKV{}`，目标形状为 `select<1`，mode 顺序为 `2>(TileShape_MNK{})`。 [epilogue_bwd.hpp 第 68 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L68)

<a id="args-eacbb503b775f6"></a> `CollectiveEpilogueFwd`：原布局为 `SmemLayoutAtomOTMA{}`，目标形状为 `select<0`，mode 顺序为 `1>(TileShape_MNK_PV{})`。 [epilogue_fwd.hpp 第 72 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L72)

<a id="args-f245f3b5bdcd65"></a> `CollectiveEpilogueFwd`：原布局为 `SmemLayoutAtomO{}`，目标形状为 `select<0`，mode 顺序为 `1>(TileShape_MNK_PV{})`。 [epilogue_fwd.hpp 第 79 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L79)

<a id="args-5560b9fa153d44"></a> `CollectiveMainloopBwdSm80`：原布局为 `SmemLayoutAtomKV{}`，目标形状为 `select<1`，mode 顺序为 `2>(TileShape_MNK{})`。 [mainloop_bwd_sm80.hpp 第 143 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L143)

<a id="args-c130504b17f506"></a> `CollectiveMainloopBwdSm80`：原布局为 `SmemLayoutAtomPdS{}`，目标形状为 `make_shape(Int<kBlockM>{}, Int<kBlockN>{})`。 [mainloop_bwd_sm80.hpp 第 156 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L156)

<a id="args-9a6eef38de5677"></a> `CollectiveMainloopBwdSm80`：原布局为 `SmemLayoutAtomQdO{}`，目标形状为 `make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})`。 [mainloop_bwd_sm80.hpp 第 132 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L132)

<a id="args-014208b3c4e92b"></a> `CollectiveMainloopBwdSm80`：原布局为 `SmemLayoutAtomQdO{}`，目标形状为 `make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages_dO>{})`。 [mainloop_bwd_sm80.hpp 第 135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L135)

<a id="args-caf5f81dc61e9f"></a> `CollectiveMainloopBwdSm90`：原布局为 `SmemLayoutAtomK{}`，目标形状为 `select<1`，mode 顺序为 `2>(TileShape_MNK{})`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 151 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L151)

<a id="args-8278477ca1e2dc"></a> `CollectiveMainloopBwdSm90`：原布局为 `SmemLayoutAtomPdS{}`，目标形状为 `make_shape(Int<kBlockM>{}, Int<kBlockN>{}, Int<kStages_dS>{})`，mode 顺序为 `std::conditional_t<PdS_Major == GMMA::Major::K`，`cute::Step<_1`，`_2`，`_3>`，`cute::Step<_2`，`_1`，`_3>>{}`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 160 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L160)

<a id="args-bd329d64b19c0a"></a> `CollectiveMainloopBwdSm90`：原布局为 `SmemLayoutAtomQdO{}`，目标形状为 `make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 143 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L143)

<a id="args-286d38f5753093"></a> `CollectiveMainloopBwdSm90`：原布局为 `SmemLayoutAtomQdO{}`，目标形状为 `make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages_dO>{})`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 146 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L146)

<a id="args-7b743dc9fba823"></a> `CollectiveMainloopBwdSm90`：原布局为 `SmemLayoutAtomV{}`，目标形状为 `select<1`，mode 顺序为 `2>(TileShape_MNK{})`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 155 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L155)

<a id="args-1215da34d82921"></a> `CollectiveMainloopFwdSm80`：原布局为 `SmemLayoutAtomQKV{}`，目标形状为 `make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})`。 [mainloop_fwd_sm80.hpp 第 92 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L92)

<a id="args-09cb0a8f942903"></a> `CollectiveMainloopFwdSm80`：原布局为 `SmemLayoutAtomQKV{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_MNK{})`。 [mainloop_fwd_sm80.hpp 第 90 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L90)

<a id="args-a09d89c7c135f4"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomK{}`，目标形状为 `make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 133 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L133)

<a id="args-6cab3ae9512810"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomP{}`，目标形状为 `select<0`，mode 顺序为 `1>(TileShape_MNK{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 170 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L170)

<a id="args-382447cb893fd0"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomQv{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_MNK_QV{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 153 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L153)

<a id="args-239a35ee816600"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomQ{}`，目标形状为 `select<0`，mode 顺序为 `2>(TileShape_MNK{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 129 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L129)

<a id="args-b514cbc503e3e5"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomVCpAsync{}`，目标形状为 `make_shape(shape<1>(TileShape_MNK{}), Int<kHeadDimV>{}, Int<kStages>{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 164 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L164)

<a id="args-0c57c9ed12c8e8"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomVMmaQV{}`，目标形状为 `make_shape(shape<1>(TileShape_MNK_QV{}), Int<kHeadDimV>{}, Int<kStages>{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 156 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L156)

<a id="args-949bb0f64e5709"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomVtMma{}`，目标形状为 `make_shape(Int<kHeadDimV>{}, shape<2>(TileShape_MNK_PV{}), Int<kStages>{})`，mode 顺序为 `std::conditional_t<MmaMajorV == GMMA::Major::K`，`cute::Step<_1`，`_2`，`_3>`，`cute::Step<_2`，`_1`，`_3>>{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 146 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L146)

<a id="args-a88414482f71a6"></a> `CollectiveMainloopFwdSm90`：原布局为 `SmemLayoutAtomVt{}`，目标形状为 `make_shape(Int<kHeadDimV>{}, shape<2>(TileShape_MNK_PV{}), Int<kStages>{})`，mode 顺序为 `std::conditional_t<TmaMajorV == GMMA::Major::K`，`cute::Step<_1`，`_2`，`_3>`，`cute::Step<_2`，`_1`，`_3>>{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L139)

<a id="args-e300eda8709c16"></a> `CollectiveMma`：原布局为 `GmmaSmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`。 [sm90_mma_multistage_gmma_rs_warpspecialized.hpp 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L175)

<a id="args-4b9679891b0220"></a> `CollectiveMma`：原布局为 `GmmaSmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 182 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L182)

<a id="args-32e2ffc6997dbe"></a> `CollectiveMma`：原布局为 `GmmaSmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L187)

<a id="args-37d4aecc3d71d0"></a> `CollectiveMma`：原布局为 `InternalSmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`。 [sm90_mma_multistage_gmma_rs_warpspecialized.hpp 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L150)

<a id="args-e0dfef0669942a"></a> `CollectiveMma`：原布局为 `InternalSmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 151 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L151)

<a id="args-775944623a2cb6"></a> `CollectiveMma`：原布局为 `InternalSmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L156)

<a id="args-69472c05fd4126"></a> `CollectiveMma`：原布局为 `InternalSmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`。 [sm90_mma_multistage_gmma_rs_warpspecialized.hpp 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L153)

<a id="args-5df416b5b198a7"></a> `CollectiveMma`：原布局为 `InternalSmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 155 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L155)

<a id="args-6428bfd74978c0"></a> `CollectiveMma`：原布局为 `InternalSmemLayoutAtomB{}`，目标形状为 `make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`，mode 顺序为 `cute::conditional_t< ::cutlass::gemm::detail::is_major<0`，`InternalStrideB>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm90_mma_tma_gmma_rs_warpspecialized.hpp 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L160)

<a id="args-96bc46c52e3ed2"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `append(LoadShapeA_MK{}, Int<DispatchPolicy::Stages>{})`，mode 顺序为 `conditional_t< ::cutlass::gemm::detail::is_major<0`，`StrideA>()`，`Step<_2`，`_1`，`_3>`，`Step<_1`，`_2`，`_3>>{}`。 [sm100_mma_cpasync_warpspecialized.hpp 第 185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L185)

<a id="args-7d1b7cfbe2be55"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}))`。 [sm70_mma_twostage.hpp 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm70_mma_twostage.hpp#L111)

<a id="args-d335c6be00766e"></a> `CollectiveMma`：原布局为 `SmemLayoutAtomA{}`，目标形状为 `make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})`。 [sm80_mma_multistage.hpp 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm80_mma_multistage.hpp#L114)

[返回tile_to_shape 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
