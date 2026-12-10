# make_tiled_copy · 调用时的参数与作用域（2）

按  操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c13611858c3c14"></a> `DefaultGemmConfigurationToCutlass3Types`：copy atom为 `Copy_Atom<UniversalCopy<double>`，目标分片/映射为 `double>{}`，值或线程布局为 `Layout<Shape <_16`，`_16>`，`Stride< _1`，`_16>>{}`，`Layout<Shape<_2`，`_1>>{}`。 [default_gemm_configuration.hpp 第 1108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1108)

<a id="args-22e048cbdb3580"></a> `DefaultGemm_Simt_OperandA`：copy atom为 `Copy_Atom<UniversalCopy<Element>`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<Shape <_32`，`_8>`，`Stride< _1`，`_32>>{}`，`Layout<Shape<_1`，`_1>>{}`。 [default_gemm_configuration.hpp 第 430 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L430)

<a id="args-47a8f270a4f09b"></a> `DefaultGemm_Simt_OperandA`：copy atom为 `Copy_Atom<UniversalCopy<Element>`，目标分片/映射为 `Element>{}`，值或线程布局为 `Layout<Shape <_32`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape<_1`，`_1>>{}`。 [default_gemm_configuration.hpp 第 445 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L445)

<a id="args-7e7ba8423d2a89"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `half_t>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _1`，`_16>>{}`，`Layout<Shape < _8`，`_1>>{}`。 [default_gemm_configuration.hpp 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L110)

<a id="args-93a0bc1393f551"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `half_t>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape < _1`，`_8>>{}`。 [default_gemm_configuration.hpp 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L91)

<a id="args-2eb7a91901c52e"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `half_t>{}`，值或线程布局为 `Layout<Shape <_32`，`_4>`，`Stride< _4`，`_1>>{}`，`Layout<Shape < _1`，`_8>>{}`。 [default_gemm_configuration.hpp 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L147)

<a id="args-b0592b566a6da7"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `tfloat32_t>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _1`，`_16>>{}`，`Layout<Shape < _4`，`_1>>{}`。 [default_gemm_configuration.hpp 第 266 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L266)

<a id="args-ae2658f30986c8"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `tfloat32_t>{}`，值或线程布局为 `Layout<Shape <_16`，`_8>`，`Stride< _8`，`_1>>{}`，`Layout<Shape < _1`，`_4>>{}`。 [default_gemm_configuration.hpp 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L230)

<a id="args-8be830ced96a28"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<cute::uint128_t>`，目标分片/映射为 `tfloat32_t>{}`，值或线程布局为 `Layout<Shape <_32`，`_4>`，`Stride< _4`，`_1>>{}`，`Layout<Shape < _1`，`_4>>{}`。 [default_gemm_configuration.hpp 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L248)

<a id="args-38a20abca3b21e"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `cute::Copy_Atom<cute::SM80_CP_ASYNC_CACHEGLOBAL<cute::uint128_t>`，目标分片/映射为 `cute::bfloat16_t>{}`，值或线程布局为 `cute::Layout<cute::Shape<cute::_16`，`cute::_8>`，`cute::Stride<cute::_1`，`cute::_16>>{}`，`cute::Layout<cute::Shape<cute::_8`，`cute::_1>>{}`。 [moe_cute_util.cuh 第 82 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L82)

<a id="args-e75d568b10c41d"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `cute::Copy_Atom<cute::SM80_CP_ASYNC_CACHEGLOBAL<cute::uint128_t>`，目标分片/映射为 `cute::bfloat16_t>{}`，值或线程布局为 `cute::Layout<cute::Shape<cute::_16`，`cute::_8>`，`cute::Stride<cute::_8`，`cute::_1>>{}`，`cute::Layout<cute::Shape<cute::_1`，`cute::_8>>{}`。 [moe_cute_util.cuh 第 51 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L51)

<a id="args-16bb07526287e9"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `cute::Copy_Atom<cute::SM80_CP_ASYNC_CACHEGLOBAL<cute::uint128_t>`，目标分片/映射为 `cute::bfloat16_t>{}`，值或线程布局为 `cute::Layout<cute::Shape<cute::_32`，`cute::_4>`，`cute::Stride<cute::_4`，`cute::_1>>{}`，`cute::Layout<cute::Shape<cute::_1`，`cute::_8>>{}`。 [moe_cute_util.cuh 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L144)

<a id="args-d44a921dd16a6d"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `cute::Copy_Atom<cute::SM80_CP_ASYNC_CACHEGLOBAL<cute::uint128_t>`，目标分片/映射为 `cute::half_t>{}`，值或线程布局为 `cute::Layout<cute::Shape<cute::_16`，`cute::_8>`，`cute::Stride<cute::_1`，`cute::_16>>{}`，`cute::Layout<cute::Shape<cute::_8`，`cute::_1>>{}`。 [moe_cute_util.cuh 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L67)

<a id="args-6e04f11408d187"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `cute::Copy_Atom<cute::SM80_CP_ASYNC_CACHEGLOBAL<cute::uint128_t>`，目标分片/映射为 `cute::half_t>{}`，值或线程布局为 `cute::Layout<cute::Shape<cute::_16`，`cute::_8>`，`cute::Stride<cute::_8`，`cute::_1>>{}`，`cute::Layout<cute::Shape<cute::_1`，`cute::_8>>{}`。 [moe_cute_util.cuh 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L36)

<a id="args-8c51a0ed8e1d7f"></a> `DefaultGemm_TensorOpSm80_OperandA`：copy atom为 `cute::Copy_Atom<cute::SM80_CP_ASYNC_CACHEGLOBAL<cute::uint128_t>`，目标分片/映射为 `cute::half_t>{}`，值或线程布局为 `cute::Layout<cute::Shape<cute::_32`，`cute::_4>`，`cute::Stride<cute::_4`，`cute::_1>>{}`，`cute::Layout<cute::Shape<cute::_1`，`cute::_8>>{}`。 [moe_cute_util.cuh 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L129)

<a id="args-1fc2457d88c943"></a> `FP8CollectiveEpilogue`：copy atom为 `Copy_Atom<UniversalCopy<uint16_t>`，目标分片/映射为 `DTypeO>{}`，值或线程布局为 `ThreadLayoutrO{}`，`ValueLayoutrO{}`。 [epilogue.cuh 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L78)

<a id="args-836c8ab2935753"></a> `FP8CollectiveEpilogue`：copy atom为 `TiledCopyOAtom{}`，目标分片/映射为 `TiledCopyOThrLayout{}`，值或线程布局为 `TiledCopyOValLayout{}`。 [epilogue.cuh 第 70 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L70)

<a id="args-34b42418262fe5"></a> `FP8GemmConfig`：copy atom为 `Copy_Atom<UniversalCopy<cute::uint128_t>`，目标分片/映射为 `Tout>{}`，值或线程布局为 `make_layout(make_shape(Int<8>{}, Int<16>{}), make_stride(Int<1>{}, Int<8>{}))`，`make_layout(make_shape(Int<8>{}, Int<1>{}), make_stride(Int<1>{}, Int<0>{}))`。 [config.h 第 74 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L74)

<a id="args-bd3683c91b7f5a"></a> `FP8GemmConfig`：copy atom为 `CpAsyncAtom{}`，目标分片/映射为 `make_layout(make_shape(Int<16>{}, Int<8>{}), make_stride(Int<8>{}, Int<1>{}))`，值或线程布局为 `make_layout(make_shape(Int<1>{}, Int<16>{}), make_stride(Int<0>{}, Int<1>{}))`。 [config.h 第 61 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L61)

<a id="args-3073f6db74ff9b"></a> `FP8GemmConfig`：copy atom为 `CpAsyncAtom{}`，目标分片/映射为 `make_layout(make_shape(Int<32>{}, Int<4>{}), make_stride(Int<4>{}, Int<1>{}))`，值或线程布局为 `make_layout(make_shape(Int<1>{}, Int<16>{}), make_stride(Int<0>{}, Int<1>{}))`。 [config.h 第 64 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/config.h#L64)

<a id="args-dc1300661ec5d7"></a> `FlashAttnBwdPostprocessConvertdQ`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [flash_bwd_postprocess_kernel.h 第 93 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L93)

<a id="args-05001625c669f0"></a> `FlashAttnBwdPostprocessConvertdQ`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `R2SLayoutAtomdQaccum{}`，`Layout<Shape<Int<IsSm90 ? 4 : 1>>>{}`。 [flash_bwd_postprocess_kernel.h 第 46 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L46)

<a id="args-c5d9501cb382a5"></a> `FlashAttnBwdPostprocessConvertdQ`：copy atom为 `Copy_Atom<UniversalCopy<uint128_t>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `G2SLayoutAtomdQaccum{}`，`Layout<Shape<_4>>{}`。 [flash_bwd_postprocess_kernel.h 第 50 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L50)

<a id="args-67aa413b433234"></a> `FlashAttnBwdPreprocess`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [flash_bwd_preprocess_kernel.h 第 50 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L50)

<a id="args-caaa780f427d58"></a> `FlashAttnBwdPreprocess`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `GmemLayoutAtomAccum{}`，`Layout<Shape<Int<kGmemElemsPerLoadAccum>>>{}`。 [flash_bwd_preprocess_kernel.h 第 58 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L58)

<a id="args-0fc8a238429bc3"></a> `FlashAttnFwdCombine`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [flash_fwd_combine_kernel.h 第 65 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L65)

<a id="args-74a99c409d4023"></a> `FlashAttnFwdCombine`：copy atom为 `GmemCopyAtomLSE{}`，目标分片/映射为 `GmemLayoutAtomLSE{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerLoadLSE>>>{}`。 [flash_fwd_combine_kernel.h 第 85 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L85)

<a id="args-3b28b3e462b608"></a> `FlashAttnFwdCombine`：copy atom为 `GmemCopyAtom{}`，目标分片/映射为 `GmemLayoutAtom{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [flash_fwd_combine_kernel.h 第 61 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L61)

<a id="args-d9434ea2576293"></a> `FlashAttnFwdCombine`：copy atom为 `cute::Copy_Atom<cute::DefaultCopy`，目标分片/映射为 `float>{}`，值或线程布局为 `S2RLayoutAtomLSE{}`，`Layout<_1>{}`。 [flash_fwd_combine_kernel.h 第 114 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L114)

<a id="args-3e7f018286955c"></a> `Flash_bwd_kernel_traits`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `GmemLayoutAtomdQaccum{}`，`Layout<Shape < _1`，`_4>>{}`。 [kernel_traits.h 第 332 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L332)

<a id="args-bfc557ea284a0e"></a> `Flash_bwd_kernel_traits`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `Layout<Shape <_8`，`_32>`，`Stride<_32`，`_1>>{}`，`Layout<Shape < _1`，`_1>>{}`。 [kernel_traits.h 第 337 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L337)

<a id="args-868e053c4b5931"></a> `Flash_bwd_kernel_traits`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `elem_type>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape < _1`，`_8>>{}`。 [kernel_traits.h 第 313 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L313)

<a id="args-38bfc1e5946314"></a> `Flash_bwd_kernel_traits`：copy atom为 `Copy_Atom<Gmem_copy_struct`，目标分片/映射为 `elem_type>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`_8>>{}`。 [kernel_traits.h 第 309 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L309)

<a id="args-15af60378c1879"></a> `Flash_fwd_kernel_traits`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtomRotcossin{}`，`Layout<Shape < _1`，`_8>>{}`。 [kernel_traits.h 第 156 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L156)

<a id="args-91ab87df061f9a"></a> `Flash_fwd_kernel_traits`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`_8>>{}`。 [kernel_traits.h 第 135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L135)

<a id="args-c4b66e81d57013"></a> `Flash_fwd_kernel_traits`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `ElementAccum>{}`，值或线程布局为 `GmemLayoutAtomOaccum{}`，`Layout<Shape < _1`，`_4>>{}`。 [kernel_traits.h 第 147 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L147)

<a id="args-d8326eeeefca3c"></a> `Flash_fwd_kernel_traits`：copy atom为 `Copy_Atom<Gmem_copy_struct`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`_8>>{}`。 [kernel_traits.h 第 131 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L131)

<a id="args-5b86fe4739e7c4"></a> `Flash_fwd_kernel_traits`：copy atom为 `Copy_Atom<UniversalCopy<uint64_t>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtomRotcossin{}`，`Layout<Shape < _1`，`_4>>{}`。 [kernel_traits.h 第 152 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/kernel_traits.h#L152)

<a id="args-96afbdaba220a6"></a> `FrgLayout`：copy atom为 `CopyAtomS2R{}`，目标分片/映射为 `Layout<Shape<Int<NumThreadsMajor>`，值或线程布局为 `Int<NumThreadsMinor>>`，`Stride<_1`，`Int<NumThreadsMajor>>>{}`，`Layout<Shape<Int<AlignmentD>`，`_1>>{}`。 [epilogue_moe_finalize.hpp 第 287 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L287)

<a id="args-dffd1c18e7eca4"></a> `FrgLayout`：copy atom为 `CopyAtomS2R{}`，目标分片/映射为 `Layout<Shape<Int<NumThreadsMinor>`，值或线程布局为 `Int<NumThreadsMajor>>`，`Stride<Int<NumThreadsMajor>`，`_1>>{}`，`Layout<Shape<_1`，`Int<AlignmentD>>>{}`。 [epilogue_moe_finalize.hpp 第 280 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/collective/epilogue_moe_finalize.hpp#L280)

<a id="args-81aeadf7c6b714"></a> `Fused_Moe_Kernel_traits_sm80`：copy atom为 `cute::Copy_Atom<cute::DefaultCopy`，目标分片/映射为 `ElementOutput>{}`，值或线程布局为 `GmemLayoutAtomO{}`，`cute::Layout<cute::Shape<cute::_1`，`cute::_8>>{}`。 [fused_moe_kernel_traits.cuh 第 150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/fused_moe_kernel_traits.cuh#L150)

<a id="args-4bec7948ba3a16"></a> `KTileIterator`：copy atom为 `CopyAtomSFA{}`，目标分片/映射为 `Layout<Shape<_1>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L501)

<a id="args-6e31ba3e6098a0"></a> `KTileIterator`：copy atom为 `CopyAtomSFA{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 646 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L646)

<a id="args-09a3e2994a89e7"></a> `KTileIterator`：copy atom为 `CopyAtomSFB{}`，目标分片/映射为 `Layout<Shape<_1>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L502)

<a id="args-feed5588da27d7"></a> `KTileIterator`：copy atom为 `CopyAtomSFB{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 648 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L648)

<a id="args-d1dccf1c0732b9"></a> `KTileIterator`：copy atom为 `SmemBlockScalingCopyAtomA{}`，目标分片/映射为 `Layout<Shape<_1>>{}`，值或线程布局为 `Layout<Shape<Int<ScaleMsPerTile>>>{}`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 465 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L465)

<a id="args-f536da2c540cad"></a> `KTileIterator`：copy atom为 `SmemBlockScalingCopyAtomA{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm120_mma_tma_blockwise_scaling.hpp 第 456 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L456)

<a id="args-b9892f472a8d2e"></a> `KTileIterator`：copy atom为 `SmemBlockScalingCopyAtomB{}`，目标分片/映射为 `Layout<Shape<_1>>{}`，值或线程布局为 `Layout<Shape<Int<ScaleNsPerTile>>>{}`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 466 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L466)

<a id="args-184a4a44a02720"></a> `KTileIterator`：copy atom为 `SmemBlockScalingCopyAtomB{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm120_mma_tma_blockwise_scaling.hpp 第 458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L458)

<a id="args-4117c868ce5502"></a> `KdaChunkFwdIntraMainloopSm100`：copy atom为 `GmemTileCopyAtomO{}`，目标分片/映射为 `GmemLayoutAtom{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerStore>>>{}`。 [kda_fwd_intra_mainloop_sm100.hpp 第 192 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L192)

<a id="args-5993bc07a47b27"></a> `KdaChunkFwdRecompWUMainloopSm100`：copy atom为 `GmemTileCopyAtomO{}`，目标分片/映射为 `GmemLayoutAtom{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerStore>>>{}`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 141 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L141)

<a id="args-2776ce23e5e5ad"></a> `MainloopSFPipelineStorage`：copy atom为 `SmemScalingCopyAtomA{}`，目标分片/映射为 `Layout<Shape<Int<LeadingScalesPerTileSFA>>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm100_blockwise_umma_builder.inl 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L141)

<a id="args-93ccbf7ff42308"></a> `MainloopSFPipelineStorage`：copy atom为 `SmemScalingCopyAtomA{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<Int<ElementsPerSFACopy>>>{}`。 [sm100_blockwise_umma_builder.inl 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L134)

<a id="args-9a4c6e6336c654"></a> `MainloopSFPipelineStorage`：copy atom为 `SmemScalingCopyAtomA{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm100_blockwise_umma_builder.inl 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L147)

<a id="args-b7ef91655a9872"></a> `MainloopSFPipelineStorage`：copy atom为 `SmemScalingCopyAtomB{}`，目标分片/映射为 `Layout<Shape<Int<LeadingScalesPerTileSFB>>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm100_blockwise_umma_builder.inl 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L175)

<a id="args-0bd64d9dbf5d8b"></a> `MainloopSFPipelineStorage`：copy atom为 `SmemScalingCopyAtomB{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<Int<ElementsPerSFBCopy>>>{}`。 [sm100_blockwise_umma_builder.inl 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L168)

<a id="args-006790b3bd4d62"></a> `MainloopSFPipelineStorage`：copy atom为 `SmemScalingCopyAtomB{}`，目标分片/映射为 `Layout<Shape<_32>>{}`，值或线程布局为 `Layout<Shape<_1>>{}`。 [sm100_blockwise_umma_builder.inl 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L181)

<a id="args-f274900811fff8"></a> `OutputWriter`：copy atom为 `Copy_Atom<DefaultCopy`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<cute::Shape<cute::_1`，`cute::Int<kGmemElemsPerLoad>>>{}`。 [output_writer.cuh 第 133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L133)

<a id="args-81707d5a36d75d"></a> `PackGQAManager`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerStore>>>{}`。 [pack_gqa.h 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L51)

<a id="args-bdb2b979775b27"></a> `PackGQAManager`：copy atom为 `GmemCopyAtomCpAsync{}`，目标分片/映射为 `GmemLayoutAtom{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [pack_gqa.h 第 37 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L37)

<a id="args-e52d3c8a808b33"></a> `PagedKVManager`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `GmemLayoutAtomKVCpAsync{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [paged_kv.h 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L51)

<a id="args-7fb8075debc680"></a> `PagedKVManager`：copy atom为 `GmemCopyAtomCpAsync{}`，目标分片/映射为 `GmemLayoutAtomKVCpAsync{}`，值或线程布局为 `Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [paged_kv.h 第 47 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L47)

<a id="args-c73cf3f8d75d85"></a> `Params`：copy atom为 `CopyAtom{}`，目标分片/映射为 `ThreadLayout{}`，值或线程布局为 `ValueLayout{}`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L142)

<a id="args-d60d52bfc95e23"></a> `Rotary`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>`，目标分片/映射为 `Element>{}`，值或线程布局为 `LayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad>>>{}`。 [rotary.h 第 101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L101)

<a id="args-ae1242e545519f"></a> `Rotary`：copy atom为 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<64>`，目标分片/映射为 `Element>{}`，值或线程布局为 `LayoutAtom{}`，`Layout<Shape<_1`，`Int<kGmemElemsPerLoad / 2>>>{}`。 [rotary.h 第 105 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L105)

[返回make_tiled_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
