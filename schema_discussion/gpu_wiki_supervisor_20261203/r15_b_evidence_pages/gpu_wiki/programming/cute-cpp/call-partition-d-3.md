# partition_D · 调用时的参数与作用域（3）

以同一 Copy 的目标 TV 布局取得目标分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5be6ea3670857c"></a> `Gather`：目标 tensor为 `cS`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1673 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1673)

<a id="args-d012d6906e9dd5"></a> `Gather`：目标 tensor为 `gO`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 1794 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1794)

<a id="args-f6c2927adca4b5"></a> `Gather`：目标 tensor为 `gmem_tensor_coord_per_cta`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 2069 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2069)

<a id="args-33c766834aec02"></a> `Gather`：目标 tensor为 `sKC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 988 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L988)

<a id="args-798434d8e80c49"></a> `Gather`：目标 tensor为 `sO`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 2053 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2053)

<a id="args-879eb69792a969"></a> `Gather`：目标 tensor为 `sQ`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 984 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L984)

<a id="args-3f0a9587f2c241"></a> `Gather`：目标 tensor为 `sVC`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 989 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L989)

<a id="args-cf52855749083e"></a> `KLoader`：目标 tensor为 `sDS`。 [load_k.cuh 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L113)

<a id="args-945c30c4cf9bc4"></a> `KLoader`：目标 tensor为 `sK`。 [load_k.cuh 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L105)

<a id="args-fd9d1680cce726"></a> `KLoader`：目标 tensor为 `sSFK`。 [load_k.cuh 第 109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L109)

<a id="args-0d7b25c41f3331"></a> `KTileIterator`：目标 tensor为 `sA`。 [sm120_mma_tma.hpp 第 374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L374)

<a id="args-b9c06e5549f760"></a> `KTileIterator`：目标 tensor为 `sB`。 [sm120_mma_tma.hpp 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L377)

<a id="args-d0b88a0dfb4dc9"></a> `KTileIterator`：目标 tensor为 `sE`。 [sm120_sparse_mma_tma.hpp 第 522 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L522)

<a id="args-acd42f5f819c96"></a> `KTileIterator`：目标 tensor为 `sSFA`。 [sm120_blockscaled_mma_tma.hpp 第 658 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L658)

<a id="args-5bc7043c830d16"></a> `KTileIterator`：目标 tensor为 `sSFA_compact`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 939 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L939)

<a id="args-eea90a539ea9ca"></a> `KTileIterator`：目标 tensor为 `sSFB`。 [sm120_blockscaled_mma_tma.hpp 第 661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L661)

<a id="args-713b1d02cecf6b"></a> `KTileIterator`：目标 tensor为 `sSFB_compact`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 943 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L943)

<a id="args-f9369f00716adc"></a> `KTileIterator`：目标 tensor为 `sScaleA`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 426 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L426)

<a id="args-be493954513850"></a> `KTileIterator`：目标 tensor为 `sScaleB`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 430 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L430)

<a id="args-6e8e4891554f84"></a> `LayoutOut`：目标 tensor为 `sS`。 [mixed_input_utils.hpp 第 610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L610)

<a id="args-e9c7c20a0aef41"></a> `LayoutOut`：目标 tensor为 `sZ`。 [mixed_input_utils.hpp 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L621)

<a id="args-8022dd1cd931c4"></a> `MainloopParams`：目标 tensor为 `sSFA`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 725 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L725)

<a id="args-1d9eecb561baae"></a> `MainloopParams`：目标 tensor为 `sSFB`。 [sm100_mma_warpspecialized_blockwise_scaling.hpp 第 729 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L729)

<a id="args-0433a44c536e39"></a> `MainloopStorage`：目标 tensor为 `gY_epi`。 [sm100_ssd_epilogue.hpp 第 292 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L292)

<a id="args-dc5ed9ccbafcaf"></a> `MainloopStorage`：目标 tensor为 `sY_epi`。 [sm100_ssd_epilogue.hpp 第 307 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L307)

<a id="args-0ad28d424b222d"></a> `MainloopStorage`：目标 tensor为 `sY_epi(_,_,_0{})`。 [sm100_ssd_epilogue.hpp 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L291)

<a id="args-f96f6f9bec461c"></a> `MainloopStorage`：目标 tensor为 `tD_epi`。 [sm100_ssd_epilogue.hpp 第 290 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L290)

<a id="args-db493636126c59"></a> `MainloopStorage`：目标 tensor为 `tDeltaA_epi`。 [sm100_ssd_epilogue.hpp 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L289)

<a id="args-9cdbc206addc74"></a> `OutputWriter`：目标 tensor为 `cO`。 [output_writer.cuh 第 144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L144)

<a id="args-5b5b5bde6ec52a"></a> `OutputWriter`：目标 tensor为 `gO`。 [output_writer.cuh 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L92)

<a id="args-fc8a0716066e63"></a> `OutputWriter`：目标 tensor为 `sO`。 [output_writer.cuh 第 73 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L73)

<a id="args-853097b42334d2"></a> `PackGQAManager`：目标 tensor为 `cO`。 [pack_gqa.h 第 171 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L171)

<a id="args-9a6f0b33f7bcea"></a> `PackGQAManager`：目标 tensor为 `sQ`。 [pack_gqa.h 第 90 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L90)

<a id="args-e1994192ddd1ac"></a> `PagedKVManager`：目标 tensor为 `cute::make_identity_tensor(Shape<Int<kBlockN>, Int<kHeadDim>>{})`。 [paged_kv.h 第 63 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L63)

<a id="args-5918e91e586296"></a> `PagedKVManager`：目标 tensor为 `cute::make_identity_tensor(Shape<Int<kBlockN>, Int<kHeadDimV>>{})`。 [paged_kv.h 第 65 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L65)

<a id="args-1011a6108a7bb9"></a> `PagedKVManager`：目标 tensor为 `sK`。 [paged_kv.h 第 217 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L217)

<a id="args-20bb14b07cc782"></a> `PagedKVManager`：目标 tensor为 `sV`。 [paged_kv.h 第 255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L255)

<a id="args-ad6397ab205ac0"></a> `Params`：目标 tensor为 `cDK`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1071 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1071)

<a id="args-86f90a341fd9bc"></a> `Params`：目标 tensor为 `cDPT`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1221)

<a id="args-bfa62c18a85e57"></a> `Params`：目标 tensor为 `cDQ`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1447)

<a id="args-3a781cc1883478"></a> `Params`：目标 tensor为 `cDV`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1092 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1092)

<a id="args-7180e818a06f0a"></a> `Params`：目标 tensor为 `cK`。 [sparse_mainloop.cuh 第 255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L255)

<a id="args-081541741a3d22"></a> `Params`：目标 tensor为 `cKV`。 [mainloop_sparse_load.cuh 第 241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L241)

<a id="args-db07b17845b3a0"></a> `Params`：目标 tensor为 `cLSE`。 [flash_fwd_combine_kernel.h 第 347 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L347)

<a id="args-37cfac4bbdfc05"></a> `Params`：目标 tensor为 `cO`。 [epilogue.cuh 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L230)

<a id="args-c421564cba19bc"></a> `Params`：目标 tensor为 `cPT`。 [sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp 第 1204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L1204)

<a id="args-6fa41fdf28a3e0"></a> `Params`：目标 tensor为 `cST`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1215)

<a id="args-17f106541501cd"></a> `Params`：目标 tensor为 `cV`。 [sparse_mainloop.cuh 第 256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L256)

<a id="args-5bc6175fc33362"></a> `Params`：目标 tensor为 `cdKV`。 [epilogue_bwd.hpp 第 246 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L246)

<a id="args-101e873403bbdd"></a> `Params`：目标 tensor为 `cute::as_position_independent_swizzle_tensor(sP)`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 1036 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1036)

<a id="args-dee60cb529cea0"></a> `Params`：目标 tensor为 `cute::conditional_return<!SdP_swapAB>(sP, sPt)`。 [mainloop_bwd_sm80.hpp 第 488 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L488)

<a id="args-52e890384700e8"></a> `Params`：目标 tensor为 `cute::conditional_return<!SdP_swapAB>(sP_pi, sPt_pi)`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 776 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L776)

<a id="args-a05938419c6b6b"></a> `Params`：目标 tensor为 `cute::conditional_return<!SdP_swapAB>(sdS, sdSt)`。 [mainloop_bwd_sm80.hpp 第 489 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L489)

<a id="args-99829bdb5b115b"></a> `Params`：目标 tensor为 `cute::conditional_return<!SdP_swapAB>(sdS_pi, sdSt_pi)`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 777 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L777)

<a id="args-2ba4f40acde761"></a> `Params`：目标 tensor为 `cute::conditional_return<!dKV_swapAB>(sdK, sdKt)`。 [epilogue_bwd.hpp 第 190 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L190)

<a id="args-123969184ee8c0"></a> `Params`：目标 tensor为 `cute::conditional_return<!dKV_swapAB>(sdV, sdVt)`。 [epilogue_bwd.hpp 第 191 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L191)

<a id="args-fc2823e78ee67b"></a> `Params`：目标 tensor为 `cute::conditional_return<!dQ_swapAB>(sdQ, sdQt)`。 [flash_bwd_postprocess_kernel.h 第 225 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L225)

<a id="args-00f9f66db6514f"></a> `Params`：目标 tensor为 `cute::make_identity_tensor(TileShape_MK{})`。 [flash_bwd_postprocess_kernel.h 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L238)

<a id="args-34a1b149529e23"></a> `Params`：目标 tensor为 `cute::make_identity_tensor(select<0, 1>(TileShape_MNK_PV{}))`。 [epilogue_fwd.hpp 第 351 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L351)

<a id="args-fc51e6160353fa"></a> `Params`：目标 tensor为 `flat_divide(sV, STSM_divide_shape{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 710 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L710)

<a id="args-3edf05e3f92975"></a> `Params`：目标 tensor为 `g`。 [store_tma.hpp 第 210 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L210)

<a id="args-5d8defcecf9aa5"></a> `Params`：目标 tensor为 `gDK`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1072 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1072)

<a id="args-b8f24462bc599e"></a> `Params`：目标 tensor为 `gDQ`。 [fmha_collective_bwd_tma_warpspecialized.hpp 第 532 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L532)

<a id="args-9b7aaf7226d915"></a> `Params`：目标 tensor为 `gDV`。 [sm100_fmha_bwd_kernel_tma_warpspecialized.hpp 第 1093 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L1093)

<a id="args-51d072d6476ac2"></a> `Params`：目标 tensor为 `gD_mc_red`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L264)

[返回partition_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
