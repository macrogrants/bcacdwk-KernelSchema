# make_tiled_copy · 调用时的参数与作用域（1）

按  操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-87755cf6b04eee"></a> copy atom为 `Atom{}`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [tiled_copy.cu 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/tiled_copy.cu#L207)

<a id="args-46e47195490863"></a> copy atom为 `CopyAtom{}`，目标分片/映射为 `Layout<Shape <Int<threads_major>`，值或线程布局为 `Int<threads_minor>>`，`Stride<                _1`，`Int<threads_major>>>{}`，`Layout<Shape<Int<Alignment>`，`_1>>{}`。 [sm90_common.inl 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L159)

<a id="args-35f88114f019ca"></a> copy atom为 `CopyAtom{}`，目标分片/映射为 `Layout<Shape <Int<threads_minor>`，值或线程布局为 `Int<threads_major>>`，`Stride<Int<threads_major>`，`_1>>{}`，`Layout<Shape<_1`，`Int<Alignment>>>{}`。 [sm90_common.inl 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L146)

<a id="args-32a1d027c939e8"></a> copy atom为 `CopyAtom{}`，目标分片/映射为 `make_layout(Shape<Int<NumRowPerBlcok>, Int<NumThreadPerRow>>{}, GenRowMajor{})`，值或线程布局为 `make_layout(Shape<_1, Int<NumElemPerThread>>{}, GenRowMajor{})`。 [hgemv_cute.cu 第 333 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L333)

<a id="args-0349d7aba1c06a"></a> copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `GmemLayoutAtomOaccum{}`，`Layout<Shape < _1`，`_4>>{}`。 [flash_fwd_kernel.h 第 1225 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_kernel.h#L1225)

<a id="args-eaa3a28bdd57e8"></a> copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentType>`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<Shape <Int<threads_major>`，`Int<threads_minor>>`，`Stride<                _1`，`Int<threads_major>>>{}`，`Layout<Shape<Int<Alignment>`，`_1>>{}`。 [sm90_common.inl 第 153 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L153)

<a id="args-b67dc8818859eb"></a> copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentType>`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<Shape <Int<threads_minor>`，`Int<threads_major>>`，`Stride<Int<threads_major>`，`_1>>{}`，`Layout<Shape<_1`，`Int<Alignment>>>{}`。 [sm90_common.inl 第 140 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L140)

<a id="args-9d886430a58b6f"></a> copy atom为 `S2GCopyAtomC{}`，目标分片/映射为 `make_layout(make_shape(Int<32>{}, Int<4>{}), make_stride(Int<4>{}, Int<1>{}))`，值或线程布局为 `make_layout(make_shape(Int<1>{}, Int<8>{}))`。 [hgemm_mma_stage_tn_cute.cu 第 357 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L357)

<a id="args-4ab03dffbc66aa"></a> copy atom为 `S2GCopyAtomC{}`，目标分片/映射为 `make_layout(make_shape(Int<s2g_thread_m>{}, Int<s2g_thread_n>{}), make_stride(Int<s2g_thread_n>{}, Int<1>{}))`，值或线程布局为 `make_layout(make_shape(Int<1>{}, Int<s2g_thread_vec_size>{}))`。 [naive_ws_hgemm_sm8x.cu 第 122 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L122)

<a id="args-57015d45213609"></a> copy atom为 `g2s_copy_atom{}`，目标分片/映射为 `make_layout(make_shape(Int<32>{}, Int<4>{}),  make_stride(Int<4>{}, Int<1>{}))`，值或线程布局为 `make_layout(make_shape(Int<1>{}, Int<8>{}))`。 [hgemm_mma_stage_tn_cute.cu 第 293 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L293)

<a id="args-d0070695a0f10b"></a> copy atom为 `g2s_copy_atom{}`，目标分片/映射为 `make_layout(make_shape(Int<g2s_thread_m>{}, Int<g2s_thread_k>{}), make_stride(Int<g2s_thread_k>{}, Int<1>{}))`，值或线程布局为 `make_layout(make_shape(Int<1>{}, Int<g2s_thread_vec_size>{}))`。 [naive_ws_hgemm_sm8x.cu 第 96 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L96)

<a id="args-c325408f5291cb"></a> `AdaBlockwiseGemmTraits`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `ElementInput>{}`，值或线程布局为 `Layout<Shape<_16`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape<_1`，`_16>>{}`。 [sm89_utils.cuh 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L161)

<a id="args-7fface3d7d2028"></a> `AdaBlockwiseGemmTraits`：copy atom为 `SmemCopyAtomS2R{}`，目标分片/映射为 `Layout<Shape<_16`，值或线程布局为 `_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape<_1`，`_8>>{}`。 [sm89_utils.cuh 第 194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L194)

<a id="args-769fb99015ae12"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<TA>`，目标分片/映射为 `TA>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape< _1`，`_1>>{}`。 [sgemm_sm80.cu 第 548 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L548)

<a id="args-587d1abe8ab69e"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<TB>`，目标分片/映射为 `TB>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape< _1`，`_1>>{}`。 [sgemm_sm80.cu 第 551 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L551)

<a id="args-79b96c88b23ced"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `TA>{}`，值或线程布局为 `Layout<Shape<_16`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [wgmma_sm90.cu 第 417 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L417)

<a id="args-384cae325c8ff8"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `TA>{}`，值或线程布局为 `Layout<Shape<_16`，`_8>>{}`，`Layout<Shape< _8`，`_1>>{}`。 [wgmma_sm90.cu 第 325 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L325)

<a id="args-9a71a4d954f517"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `TA>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>>{}`，`Layout<Shape< _4`，`_1>>{}`。 [sgemm_sm80.cu 第 471 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L471)

<a id="args-0cc45686229496"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `TB>{}`，值或线程布局为 `Layout<Shape<_16`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [wgmma_sm90.cu 第 420 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L420)

<a id="args-585e68d14d771a"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `TB>{}`，值或线程布局为 `Layout<Shape<_16`，`_8>>{}`，`Layout<Shape< _8`，`_1>>{}`。 [wgmma_sm90.cu 第 328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L328)

<a id="args-f6b13b972b5bc8"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `TB>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>>{}`，`Layout<Shape< _4`，`_1>>{}`。 [sgemm_sm80.cu 第 474 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L474)

<a id="args-1994c754bb4bba"></a> `Alpha`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `cute::half_t>{}`，值或线程布局为 `Layout<Shape<_16`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape< _1`，`_8>>{}`。 [sgemm_sm80.cu 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L368)

<a id="args-c84bd13c850f64"></a> `Alpha`：copy atom为 `Copy_Atom<UniversalCopy<TA>`，目标分片/映射为 `TA>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape< _1`，`_1>>{}`。 [sgemm_2.cu 第 366 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L366)

<a id="args-748fdfd0b28d84"></a> `Alpha`：copy atom为 `Copy_Atom<UniversalCopy<TB>`，目标分片/映射为 `TB>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>`，`Stride<_8`，`_1>>{}`，`Layout<Shape< _1`，`_1>>{}`。 [sgemm_2.cu 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L369)

<a id="args-5c682df8380b9b"></a> `Alpha`：copy atom为 `Copy_Atom<UniversalCopy<uint128_t>`，目标分片/映射为 `TA>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>>{}`，`Layout<Shape< _4`，`_1>>{}`。 [sgemm_2.cu 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L285)

<a id="args-f589b87790620b"></a> `Alpha`：copy atom为 `Copy_Atom<UniversalCopy<uint128_t>`，目标分片/映射为 `TB>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>>{}`，`Layout<Shape< _4`，`_1>>{}`。 [sgemm_2.cu 第 288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_2.cu#L288)

<a id="args-a8142aba3c9e7e"></a> `AmpereUnpredicatedFprop`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `ElementAct>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape < _1`，`_4>>{}`。 [ampere_conv_kernel.h 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L141)

<a id="args-8dbe8ef25ee33d"></a> `AmpereUnpredicatedFprop`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>`，目标分片/映射为 `ElementFlt>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape < _1`，`_4>>{}`。 [ampere_conv_kernel.h 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L115)

<a id="args-da38486d498b9e"></a> `AmpereUnpredicatedFprop`：copy atom为 `Copy_Atom<UniversalCopy<uint128_t>`，目标分片/映射为 `ElementAct>{}`，值或线程布局为 `Layout<Shape <_8`，`_16>`，`Stride<_1`，`_8>>{}`，`Layout<Shape <_4`，`_1>>{}`。 [ampere_conv_kernel.h 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L165)

<a id="args-c77b972631675f"></a> `CollectiveEpilogue`：copy atom为 `Copy_Atom<UniversalCopy<uint16_t>`，目标分片/映射为 `DTypeO>{}`，值或线程布局为 `ThreadLayoutrO{}`，`ValueLayoutrO{}`。 [epilogue.cuh 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L121)

<a id="args-13cf55b759597b"></a> `CollectiveEpilogue`：copy atom为 `TiledCopyOAtom{}`，目标分片/映射为 `TiledCopyOThrLayout{}`，值或线程布局为 `TiledCopyOValLayout{}`。 [epilogue.cuh 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L113)

<a id="args-288a6ba367e174"></a> `CollectiveEpilogueBwd`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [epilogue_bwd.hpp 第 46 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L46)

<a id="args-2f6fb35601c101"></a> `CollectiveEpilogueBwdGQA`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `R2GLayoutAtomdKVaccum{}`，`Layout<Shape < _1>>{}`。 [epilogue_bwd.hpp 第 345 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L345)

<a id="args-2f0970f02d709d"></a> `CollectiveEpilogueBwdGQA`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `R2SLayoutAtomdKVaccum{}`，`Layout<Shape < _4>>{}`。 [epilogue_bwd.hpp 第 341 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L341)

<a id="args-dcdedcaf1cd660"></a> `CollectiveEpilogueFwd`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerStore>>>{}`。 [epilogue_fwd.hpp 第 66 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L66)

<a id="args-d8c8b6abcecfa4"></a> `CollectiveEpilogueFwd`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [epilogue.cuh 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L89)

<a id="args-6edf75db5c29fd"></a> `CollectiveLoadVector`：copy atom为 `Copy_Atom<UniversalCopy<ElementSrc>`，目标分片/映射为 `ElementDst>{}`，值或线程布局为 `thr_layout`，`val_layout`。 [load_predicated.hpp 第 126 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_predicated.hpp#L126)

<a id="args-36af1741411667"></a> `CollectiveMainloopBwdSm80`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `R2SLayoutAtomdQaccum{}`，`Layout<Shape < _1>>{}`。 [mainloop_bwd_sm80.hpp 第 189 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L189)

<a id="args-b68c5d9c651fc0"></a> `CollectiveMainloopBwdSm80`：copy atom为 `GmemCopyAtomLSE{}`，目标分片/映射为 `GmemLayoutAtomLSE{}`，值或线程布局为 `Layout<Shape<_4>>{}`。 [mainloop_bwd_sm80.hpp 第 222 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L222)

<a id="args-63ef23eaf3971a"></a> `CollectiveMainloopBwdSm80`：copy atom为 `GmemCopyAtom{}`，目标分片/映射为 `GmemLayoutAtom{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [mainloop_bwd_sm80.hpp 第 217 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L217)

<a id="args-a147a89cba8d16"></a> `CollectiveMainloopBwdSm90`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `R2SLayoutAtomdQaccum{}`，`Layout<Shape < _4>>{}`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 196 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L196)

<a id="args-fd8d9e3f0ca412"></a> `CollectiveMainloopFwdSm80`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtomAppend{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [mainloop_fwd_sm80.hpp 第 141 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L141)

<a id="args-776ba325d747ef"></a> `CollectiveMainloopFwdSm80`：copy atom为 `GmemCopyAtom{}`，目标分片/映射为 `GmemLayoutAtom{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [mainloop_fwd_sm80.hpp 第 120 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L120)

<a id="args-231245f42e8e71"></a> `CollectiveMainloopFwdSm90`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L232)

<a id="args-fe17c5a16ce31c"></a> `CollectiveMainloopFwdSm90`：copy atom为 `Copy_Atom<SM75_U16x8_LDSM_T`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<LDSM_thread_shape`，`LDSM_thread_stride>{}`，`Layout<LDSM_value_shape`，`LDSM_value_stride>{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 189 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L189)

<a id="args-339381cfe4a1aa"></a> `CollectiveMainloopFwdSm90`：copy atom为 `Copy_Atom<SM90_U32x4_STSM_N`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<STSM_thread_shape`，`STSM_thread_stride>{}`，`Layout<STSM_value_shape`，`STSM_value_stride>{}`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L204)

<a id="args-fd3b1e23b86281"></a> `CollectiveMma`：copy atom为 `SmemScalingCopyAtomA{}`，目标分片/映射为 `Layout<Shape<_1>>{}`，值或线程布局为 `Layout<Shape<Int<LeadingScalesPerTileSFA>>>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 289 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L289)

<a id="args-cc517beb88c882"></a> `CollectiveMma`：copy atom为 `SmemScalingCopyAtomB{}`，目标分片/映射为 `Layout<Shape<_1>>{}`，值或线程布局为 `Layout<Shape<Int<LeadingScalesPerTileSFB>>>{}`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 290 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L290)

<a id="args-e6cb0809b70cf6"></a> `ConsumerStoreCallbacks`：copy atom为 `CopyAtomR2G{}`，目标分片/映射为 `Layout<Shape<Int<ThreadsMajor>`，值或线程布局为 `Int<ThreadsMinor>>`，`Stride<_1`，`Int<ThreadsMajor>>>{}`，`Layout<Shape<Int<VecSize>`，`_1>>{}`。 [sm90_visitor_scatter.hpp 第 310 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L310)

<a id="args-7513d15292d96b"></a> `ConsumerStoreCallbacks`：copy atom为 `CopyAtomR2G{}`，目标分片/映射为 `Layout<Shape<Int<ThreadsMinor>`，值或线程布局为 `Int<ThreadsMajor>>`，`Stride<Int<ThreadsMajor>`，`_1>>{}`，`Layout<Shape<_1`，`Int<VecSize>>>{}`。 [sm90_visitor_scatter.hpp 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L303)

<a id="args-ded234699109ba"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `ElementInput>{}`，值或线程布局为 `Layout< Shape<_1`，`ThreadCount>`，`Stride<_0`，`_1>>{}`，`Layout<_1>{}`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 1589 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1589)

<a id="args-9a4b7d65476685"></a> `ConsumerStoreCallbacks`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `ElementScalar>{}`，值或线程布局为 `Layout< Shape<_1`，`ThreadCount>`，`Stride<_0`，`_1>>{}`，`Layout<_1>{}`。 [sm100_visitor_compute_tma_warpspecialized.hpp 第 455 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L455)

<a id="args-b7a0a4b4065d26"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentTypeA>`，目标分片/映射为 `ElementA>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>>{}`，`Layout<Shape< _2`，`_1>>{}`。 [default_gemm_configuration.hpp 第 819 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L819)

<a id="args-4c90da4ec774b6"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentTypeB>`，目标分片/映射为 `ElementB>{}`，值或线程布局为 `Layout<Shape<_32`，`_8>>{}`，`Layout<Shape< _2`，`_1>>{}`。 [default_gemm_configuration.hpp 第 829 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L829)

<a id="args-a968a4cb85dc9d"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementA>`，目标分片/映射为 `ElementA>{}`，值或线程布局为 `Layout<Shape <_16`，`_16>`，`Stride<_16`，`_1>>{}`。 [default_gemm_configuration.hpp 第 880 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L880)

<a id="args-75d04e13cd4786"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementB>`，目标分片/映射为 `ElementB>{}`，值或线程布局为 `Layout<Shape <_16`，`_16>`，`Stride<_16`，`_1>>{}`。 [default_gemm_configuration.hpp 第 890 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L890)

<a id="args-89f103117065ff"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `double>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _1`，`_16>>{}`，`Layout<Shape<_2`，`_1>>{}`。 [default_gemm_configuration.hpp 第 1146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1146)

<a id="args-0f0f7a7fe42874"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `double>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape < _1`，`_2>>{}`。 [default_gemm_configuration.hpp 第 1340 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1340)

<a id="args-bf619227af928b"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `int8_t>{}`，值或线程布局为 `Layout<Shape <_32`，`_4>`，`Stride< _4`，`_1>>{}`，`Layout<Shape<_1`，`Int<kAlignmentA>>>{}`。 [default_gemm_configuration.hpp 第 367 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L367)

<a id="args-fb94f4dc7cc00a"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `int8_t>{}`，值或线程布局为 `Layout<Shape <_32`，`_4>`，`Stride< _4`，`_1>>{}`，`Layout<Shape<_1`，`Int<kAlignmentB>>>{}`。 [default_gemm_configuration.hpp 第 383 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L383)

<a id="args-58b1972d4753e2"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<double>`，目标分片/映射为 `double>{}`，值或线程布局为 `Layout<Shape < _8`，`_16>`，`Stride<_16`，`_1>>{}`，`Layout<Shape<_1`，`_1>>{}`。 [default_gemm_configuration.hpp 第 1066 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1066)

<a id="args-28d99a4a96ac24"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<UniversalCopy<cute::uint32_t>`，目标分片/映射为 `ElementA>{}`，值或线程布局为 `Layout<Shape <_32`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape < _1`，`_4>>{}`。 [default_gemm_configuration.hpp 第 555 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L555)

<a id="args-283c9253b3b55c"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<UniversalCopy<cute::uint32_t>`，目标分片/映射为 `ElementB>{}`，值或线程布局为 `Layout<Shape <_32`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape < _1`，`_4>>{}`。 [default_gemm_configuration.hpp 第 572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L572)

<a id="args-708ac256ea5af9"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<UniversalCopy<cute::uint8_t>`，目标分片/映射为 `ElementA>{}`，值或线程布局为 `Layout<Shape <_32`，`_8>`，`Stride< _1`，`_32>>{}`，`Layout<Shape < _1`，`_1>>{}`。 [default_gemm_configuration.hpp 第 625 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L625)

<a id="args-7dc45d225e5d42"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<UniversalCopy<cute::uint8_t>`，目标分片/映射为 `ElementB>{}`，值或线程布局为 `Layout<Shape <_32`，`_8>`，`Stride< _1`，`_32>>{}`，`Layout<Shape < _1`，`_1>>{}`。 [default_gemm_configuration.hpp 第 700 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L700)

[返回make_tiled_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
