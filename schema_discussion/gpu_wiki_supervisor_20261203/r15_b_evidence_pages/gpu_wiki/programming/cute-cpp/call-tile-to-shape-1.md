# tile_to_shape · 调用时的参数与作用域（1）

将已有布局按目标逻辑形状重复铺开，存储大小由最终映射决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-634fa75c0d7637"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<InputT>{}`，目标形状为 `Layout< Shape<Int<T::PAGE_BLOCK_SIZE>`，mode 顺序为 `Int<64>>`，`Stride<Int<T::HEAD_DIM_K>`，`_1> >{}`。 [splitkv_mla.cuh 第 1306 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1306)

<a id="args-92ebeb9936e774"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<InputT>{}`，目标形状为 `Shape<Int<T::BLOCK_SIZE_M>`，mode 顺序为 `Int<T::HEAD_DIM_K>>{}`。 [splitkv_mla.cuh 第 1291 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L1291)

<a id="args-12c4fcc5f251d4"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<InputT>{}`，目标形状为 `Shape<Int<T::BLOCK_SIZE_M>`，mode 顺序为 `Int<T::HEAD_DIM_V>>{}`。 [splitkv_mla.cuh 第 624 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L624)

<a id="args-e5bce70791be77"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tbf16>{}`，目标形状为 `make_shape(Int<kTileM / 2>{}, Int<kTileN>{})`。 [stem_oam_gemm_dim128.cu 第 38 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L38)

<a id="args-0b55482245366c"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tbf16>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})`。 [stem_oam_gemm_dim128.cu 第 33 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L33)

<a id="args-cdea36419f6448"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tbf16>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileN>{})`。 [stem_oam_gemm_dim128.cu 第 41 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L41)

<a id="args-dc969a089c1181"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tbf16>{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [stem_oam_gemm_dim128.cu 第 35 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/stem/stem_oam_gemm_dim128.cu#L35)

<a id="args-7871509b624b0f"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kBlockSize>{}, Int<kTileK>{})`。 [smallm_bf16_dim128_static.cu 第 96 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L96)

<a id="args-c50188a0c8e68c"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kHeadsPerGroup>{}, Int<kTileK>{})`。 [smallm_bf16_dim128_static.cu 第 93 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L93)

<a id="args-a499f875e7ea91"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kDownTileK>{}, Int<kStage>{})`。 [count_and_gather.cu 第 398 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L398)

<a id="args-9bc75197d9b303"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{})`。 [smallm_bf16_dim128_static.cu 第 74 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L74)

<a id="args-95fba2798d645e"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})`。 [gemm_bf16xfp32.cu 第 431 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L431)

<a id="args-825f291f225422"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileN>{})`。 [smallm_bf16_dim128_static.cu 第 83 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L83)

<a id="args-7c56793ab179bb"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [smallm_bf16_dim128_static.cu 第 76 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L76)

<a id="args-9f7a99b0dbbac7"></a> 原布局为 `GMMA::Layout_K_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kWarpGroupN>{}, Int<2>{}, Int<kStage>{})`。 [gemm_bf16xfp32.cu 第 433 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L433)

<a id="args-c4d39a3ec57a78"></a> 原布局为 `GMMA::Layout_K_SW64_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kDownTileK>{}, Int<kStage>{})`。 [count_and_gather.cu 第 395 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L395)

<a id="args-c312b55e2306b1"></a> 原布局为 `GMMA::Layout_K_SW64_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileN>{}, Int<kWarpGroupN>{})`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu 第 110 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L110)

<a id="args-64107719daa2c5"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<TY>{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileM>{}, Int<kWarpGroupN>{})`。 [gemm_bf16xfp32.cu 第 436 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L436)

<a id="args-890cc87574f980"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileM>{})`。 [smallm_bf16_dim128_static.cu 第 80 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L80)

<a id="args-917ef251516b06"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kBlockSize>{})`。 [smallm_bf16_dim128_static.cu 第 97 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L97)

<a id="args-92314bff392b14"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kHeadsPerGroup>{})`。 [smallm_bf16_dim128_static.cu 第 99 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L99)

<a id="args-029742cc0bd319"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})`。 [smallm_bf16_dim128_static.cu 第 85 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L85)

<a id="args-758f568319a943"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<Tout>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kHeadsPerGroup>{})`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L133)

<a id="args-e4210ccf68be02"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<Tout>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileM>{}, Int<1>{})`。 [smallm_bf16_dim128_static.cu 第 87 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L87)

<a id="args-8ea3d306842e6b"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<cute::int64_t>{}`，目标形状为 `Shape<Int<256/(64/16)>`，mode 顺序为 `Int<T::PAGE_BLOCK_SIZE>>{}`，`LayoutRight{}`。 [splitkv_mla.cuh 第 580 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L580)

<a id="args-4b1f2a5839ab44"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<float>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kHeadsPerGroup>{})`。 [smallm_bf16_dim128_static.cu 第 101 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L101)

<a id="args-40ccfb8d03fc27"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<float>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileM>{}, Int<1>{})`。 [smallm_bf16_dim128_static.cu 第 90 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static.cu#L90)

<a id="args-be95c6afae739e"></a> 原布局为 `GMMA::Layout_MN_SW128_Atom<float>{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileM>{}, Int<kWarpGroupN>{})`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu 第 119 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L119)

<a id="args-185eee2173bc1f"></a> 原布局为 `GMMA::Layout_MN_SW64_Atom<Tin>{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileM>{}, Int<kWarpGroupN>{})`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu 第 107 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static.cu#L107)

<a id="args-6a7d10e3cd5216"></a> 原布局为 `GMMA::Layout_MN_SW64_Atom<Tout>{}`，目标形状为 `make_shape(Int<kTileN / 2>{}, Int<kTileM>{})`。 [count_and_gather.cu 第 386 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L386)

<a id="args-d34a0c3c2823df"></a> 原布局为 `SmemLayoutAtomC{}`，目标形状为 `make_shape(Int<kMmaPM>{}, Int<kMmaPN>{}, Int<kSmemLayoutCBatch>{})`。 [hgemm_mma_stage_tn_cute.cu 第 329 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L329)

<a id="args-ad47f3c6404cb4"></a> 原布局为 `SmemLayoutAtom{}`，目标形状为 `make_shape(Int<BM>{}, Int<BK>{}, Int<KStage>{})`。 [hgemm_mma_stage_tn_cute.cu 第 230 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L230)

<a id="args-7c966a17781437"></a> 原布局为 `SmemLayoutAtom{}`，目标形状为 `make_shape(Int<BN>{}, Int<BK>{}, Int<KStage>{})`。 [hgemm_mma_stage_tn_cute.cu 第 232 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L232)

<a id="args-9f6af38f44d6bf"></a> 原布局为 `SmemLayoutAtom{}`，目标形状为 `make_shape(Int<kCTAM>{}, Int<kCTAK>{}, Int<kStage>{})`。 [naive_ws_hgemm_sm8x.cu 第 65 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L65)

<a id="args-f91e9e02c2bd23"></a> 原布局为 `SmemLayoutAtom{}`，目标形状为 `make_shape(Int<kCTAN>{}, Int<kCTAK>{}, Int<kStage>{})`。 [naive_ws_hgemm_sm8x.cu 第 68 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L68)

<a id="args-891c2b12ec465d"></a> 原布局为 `SmemLayoutAtom{}`，目标形状为 `make_shape(Int<kMmaPermuteM>{}, Int<kMmaPermuteN>{}, Int<kSmemStageAcc>{})`。 [naive_ws_hgemm_sm8x.cu 第 77 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L77)

<a id="args-92aaef3c43b7c7"></a> 原布局为 `atom`，目标形状为 `mn_shape`，mode 顺序为 `order`。 [mma_traits_sm100.hpp 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L120)

<a id="args-9959d3d9377ce7"></a> 原布局为 `base_atom_type{}`，目标形状为 `Shape<Int<MN>`，mode 顺序为 `Int<K>>{}`，`Step<_1`，`_2>{}`。 [helpers.cuh 第 96 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L96)

<a id="args-34e911e56750fc"></a> 原布局为 `base_atom_type{}`，目标形状为 `Shape<Int<MN>`，mode 顺序为 `Int<K>>{}`，`Step<_2`，`_1>{}`。 [helpers.cuh 第 121 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/kerutils/include/kerutils/device/sm100/helpers.cuh#L121)

<a id="args-1e0704ad573f80"></a> `AdaBlockwiseGemmTraits`：原布局为 `SmemAtomLayoutLoad{}`，目标形状为 `Shape<Int<kTileM>`，mode 顺序为 `Int<kTileK>`，`Int<Stages>>{}`。 [sm89_utils.cuh 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L171)

<a id="args-f7a5d373240265"></a> `AdaBlockwiseGemmTraits`：原布局为 `SmemAtomLayoutLoad{}`，目标形状为 `Shape<Int<kTileN>`，mode 顺序为 `Int<kTileK>`，`Int<Stages>>{}`。 [sm89_utils.cuh 第 173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L173)

<a id="args-ae89e67d1b6f01"></a> `AdaBlockwiseGemmTraits`：原布局为 `SmemAtomLayoutStore{}`，目标形状为 `Shape<Int<kTileM>`，mode 顺序为 `Int<kTileN>>{}`。 [sm89_utils.cuh 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L185)

<a id="args-5d8f668cfa031e"></a> `AdaBlockwiseGemmTraits`：原布局为 `make_layout(SmemTileShapeSFA{})`，目标形状为 `make_shape(shape<0>(ScalePerTileShape{}), shape<2>(ScalePerTileShape{}), Int<Stages>{})`。 [sm89_utils.cuh 第 221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L221)

<a id="args-b66f167f20efbd"></a> `AdaBlockwiseGemmTraits`：原布局为 `make_layout(SmemTileShapeSFB{})`，目标形状为 `make_shape(shape<1>(ScalePerTileShape{}), shape<2>(ScalePerTileShape{}), Int<Stages>{})`。 [sm89_utils.cuh 第 232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L232)

<a id="args-abb5c0cf0976d2"></a> `Alpha`：原布局为 `GMMA::Layout_K_SW128_Atom<TA>{}`，目标形状为 `make_shape(bM,bK,bP)`。 [wgmma_sm90.cu 第 413 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L413)

<a id="args-16908ed677636a"></a> `Alpha`：原布局为 `GMMA::Layout_K_SW128_Atom<TB>{}`，目标形状为 `make_shape(bN,bK,bP)`。 [wgmma_sm90.cu 第 414 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L414)

<a id="args-d7ea51cc1b9f05"></a> `Alpha`：原布局为 `GMMA::Layout_MN_SW128_Atom<TA>{}`，目标形状为 `make_shape(bM,bK,bP)`。 [wgmma_sm90.cu 第 321 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L321)

<a id="args-df2429528b93e2"></a> `Alpha`：原布局为 `GMMA::Layout_MN_SW128_Atom<TB>{}`，目标形状为 `make_shape(bN,bK,bP)`。 [wgmma_sm90.cu 第 322 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/hopper/wgmma_sm90.cu#L322)

<a id="args-39d83d816903f7"></a> `Alpha`：原布局为 `UMMA::Layout_K_SW128_Atom<TypeC>{}`，目标形状为 `make_shape(size<0>(epi_tiler), size<1>(epi_tiler))`。 [05_mma_tma_epi_sm100.cu 第 583 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L583)

<a id="args-a926e7c679f295"></a> `Alpha`：原布局为 `UMMA::Layout_K_SW128_Atom<TypeD>{}`，目标形状为 `make_shape(size<0>(epi_tiler), size<1>(epi_tiler))`。 [05_mma_tma_epi_sm100.cu 第 587 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L587)

<a id="args-7c708d3247687e"></a> `Alpha`：原布局为 `sA_atom`，目标形状为 `make_shape(bM, bK, bP)`。 [sgemm_sm80.cu 第 542 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L542)

<a id="args-eb9d57fc1ad75a"></a> `Alpha`：原布局为 `sA_atom`，目标形状为 `make_shape(bN, bK, bP)`。 [sgemm_sm80.cu 第 543 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L543)

<a id="args-62d3a9bbe92f53"></a> `Alpha`：原布局为 `swizzle_atom`，目标形状为 `make_shape(bM,bK,bP)`。 [sgemm_sm80.cu 第 362 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L362)

<a id="args-94424acc767773"></a> `Alpha`：原布局为 `swizzle_atom`，目标形状为 `make_shape(bN,bK,bP)`。 [sgemm_sm80.cu 第 363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/cute/tutorial/sgemm_sm80.cu#L363)

<a id="args-89a76772895764"></a> `AttentionKVCachePrefillConfig`：原布局为 `SLayoutKAtom{}`，目标形状为 `make_shape(Int<kBlockSize>{}, Int<kTileK>{})`。 [config.h 第 127 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L127)

<a id="args-ae39b0a4500ea2"></a> `AttentionKVCachePrefillConfig`：原布局为 `SLayoutKAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 119 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L119)

<a id="args-03a4f187c3f5ec"></a> `AttentionKVCachePrefillConfig`：原布局为 `SLayoutQAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{})`。 [config.h 第 118 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L118)

<a id="args-0a6f12c575757e"></a> `AttentionKVCachePrefillConfig`：原布局为 `SLayoutVAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kBlockSize>{})`。 [config.h 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L129)

<a id="args-d5393fc8838b7f"></a> `AttentionKVCachePrefillConfig`：原布局为 `SLayoutVAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kTileN>{}, Int<kStage>{})`。 [config.h 第 121 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L121)

<a id="args-0226305a6c5ec1"></a> `AttentionKVCachePrefillConfig`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM / kWarpgroupM>{}, Int<kTileV>{})`。 [config.h 第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L130)

<a id="args-70a7968d0a9109"></a> `AttentionKVCachePrefillConfig`：原布局为 `SLayoutYAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileV>{})`。 [config.h 第 124 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L124)

<a id="args-7996fb0aa6c2d0"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutKAtom{}`，目标形状为 `make_shape(Int<kBlockSize>{}, Int<kTileK>{})`。 [config.h 第 262 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L262)

<a id="args-c9fab667bff313"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutKAtom{}`，目标形状为 `make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})`。 [config.h 第 246 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L246)

<a id="args-0de1bcaf8bd360"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutQAtom{}`，目标形状为 `make_shape(Int<kTileM>{}, Int<kTileK>{})`。 [config.h 第 245 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L245)

<a id="args-76adba22d2c89f"></a> `AttentionKVCachePrefillQKTokenVTensorFp8Config`：原布局为 `SLayoutVAtom{}`，目标形状为 `make_shape(Int<kTileV>{}, Int<kBlockSize>{})`。 [config.h 第 264 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/prefill/config.h#L264)

[返回tile_to_shape 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
