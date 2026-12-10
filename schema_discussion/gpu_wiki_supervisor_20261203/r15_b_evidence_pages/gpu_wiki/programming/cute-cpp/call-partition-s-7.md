# partition_S · 调用时的参数与作用域（7）

以 Copy 的线程/值布局取得源端分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a7b288d0739810"></a> `TensorStorage`：源 tensor为 `gZ`。 [mixed_input_utils.hpp 第 1129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1129)

<a id="args-a2e9649ae9a523"></a> `TensorStorage`：源 tensor为 `sB`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 832 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L832)

<a id="args-04aa37d6c8a090"></a> `TensorStorage`：源 tensor为 `sB(_,_,_,_0{})`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L868)

<a id="args-8705a4b85e9846"></a> `TensorStorage`：源 tensor为 `sP`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 972 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L972)

<a id="args-7d5e5b2acbc709"></a> `TensorStorage`：源 tensor为 `sS`。 [mixed_input_utils.hpp 第 1209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1209)

<a id="args-3ac7ea459566b2"></a> `TensorStorage`：源 tensor为 `sY_epi`。 [sm90_ssd_epilogue.hpp 第 567 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L567)

<a id="args-40afd1c8f0cc9c"></a> `TensorStorage`：源 tensor为 `sZ`。 [mixed_input_utils.hpp 第 1217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1217)

<a id="args-f35ac5c07825d4"></a> `TensorStorage`：源 tensor为 `tCsDelta(_,_,_,pipeline_delta_consumer_state.index())`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 882 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L882)

<a id="args-46de6f3cb3c9af"></a> `TensorStorage`：源 tensor为 `tCsDeltaA(_,_,_,pipeline_delta_consumer_state.index())`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 884 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L884)

<a id="args-7fb39bceffa6c0"></a> `TensorStorage`：源 tensor为 `tCsS`。 [mixed_input_utils.hpp 第 1193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1193)

<a id="args-6545aa1d1f2839"></a> `TensorStorage`：源 tensor为 `tCsZ`。 [mixed_input_utils.hpp 第 1202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1202)

<a id="args-c2673b3913d659"></a> `TensorStorage`：源 tensor为 `tIntra`。 [sm100_ssd_gemm_tma_warpspecialized.hpp 第 961 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L961)

<a id="args-46effe40dcaf78"></a> `TensorStorageEpi`：源 tensor为 `tStS_v`。 [sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp 第 998 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L998)

<a id="args-741c50b3843a31"></a> `TensorTransposedSmemB`：源 tensor为 `flatten(s_tile(_, make_coord(_0{}, _0{})))`。 [sm90_wgmma_transpose.hpp 第 380 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L380)

<a id="args-b7c74a68516494"></a> `TensorTransposedSmemB`：源 tensor为 `flatten(s_tile(_, make_coord(warp_tile_coord[warp_tile][0], warp_tile_coord[warp_tile][1])))`。 [sm90_wgmma_transpose.hpp 第 427 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L427)

<a id="args-0e92e8b9c9af13"></a> `TensorTransposedSmemB`：源 tensor为 `sB(_,_,read_stage)`。 [sm90_wgmma_transpose.hpp 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L210)

<a id="args-d6b51612240f77"></a> `ThrCopy`：源 tensor为 `STensor&& stensor`。 [copy_atom.hpp 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_atom.hpp#L368)

<a id="args-ad9f10ae27f495"></a> `TiledBMM2`：源 tensor为 `tCtAcc1`。 [tgv_gqa.cuh 第 963 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L963)

<a id="args-842e69695b8688"></a> `TiledCopy`：源 tensor为 `cT_epi`。 [sm90_visitor_tma_warpspecialized.hpp 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L78)

<a id="args-f1944bf73eb6dd"></a> `TiledCopyT2R`：源 tensor为 `sC_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1039 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1039)

<a id="args-947d13379bf27d"></a> `TiledCopyT2R`：源 tensor为 `sD_epi`。 [sm100_epilogue_tma_warpspecialized.hpp 第 1059 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_tma_warpspecialized.hpp#L1059)

<a id="args-f9cb3c2ad0bb01"></a> `TiledMMA`：源 tensor为 `gK`。 [flash_bwd_kernel.h 第 203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L203)

<a id="args-589bca9273469f"></a> `TiledMMA`：源 tensor为 `gO`。 [flash_bwd_kernel.h 第 202 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L202)

<a id="args-55813c57ebba2c"></a> `TiledMMA`：源 tensor为 `gQ`。 [flash_bwd_kernel.h 第 198 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L198)

<a id="args-a476cd31b095cc"></a> `TiledMMA`：源 tensor为 `gV`。 [flash_bwd_kernel.h 第 205 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L205)

<a id="args-1e71ae2fa11dce"></a> `TiledMMA`：源 tensor为 `gdO`。 [flash_bwd_kernel.h 第 200 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L200)

<a id="args-36d4ede638a610"></a> `TiledMMA`：源 tensor为 `sK`。 [flash_bwd_kernel.h 第 250 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L250)

<a id="args-d305fdc2761dab"></a> `TiledMMA`：源 tensor为 `sKt`。 [flash_bwd_kernel.h 第 284 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L284)

<a id="args-f71bc5b0ae2f4f"></a> `TiledMMA`：源 tensor为 `sPt`。 [flash_bwd_kernel.h 第 270 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L270)

<a id="args-a8b4d964fe0b68"></a> `TiledMMA`：源 tensor为 `sQ`。 [flash_bwd_kernel.h 第 244 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L244)

<a id="args-e74bde6a9ddbdb"></a> `TiledMMA`：源 tensor为 `sQt`。 [flash_bwd_kernel.h 第 276 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L276)

<a id="args-c3de340efb0c99"></a> `TiledMMA`：源 tensor为 `sV`。 [flash_bwd_kernel.h 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L253)

<a id="args-0a49e668b4f2c7"></a> `TiledMMA`：源 tensor为 `sdK`。 [flash_bwd_kernel.h 第 772 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L772)

<a id="args-99f831d1bf7a00"></a> `TiledMMA`：源 tensor为 `sdO`。 [flash_bwd_kernel.h 第 245 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L245)

<a id="args-144e295e75403c"></a> `TiledMMA`：源 tensor为 `sdOt`。 [flash_bwd_kernel.h 第 275 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L275)

<a id="args-01ddc3efef0366"></a> `TiledMMA`：源 tensor为 `sdQ`。 [flash_bwd_kernel.h 第 207 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L207)

<a id="args-9f2b41c48ed1ee"></a> `TiledMMA`：源 tensor为 `sdS`。 [flash_bwd_kernel.h 第 280 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L280)

<a id="args-3a715733dd5c5d"></a> `TiledMMA`：源 tensor为 `sdSt`。 [flash_bwd_kernel.h 第 271 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L271)

<a id="args-8cb63d3ae35336"></a> `TiledMMA`：源 tensor为 `sdV`。 [flash_bwd_kernel.h 第 774 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_kernel.h#L774)

<a id="args-0b0013d1399298"></a> `TiledMma`：源 tensor为 `flat_divide(cD, EpilogueTile{})`。 [sm90_epilogue_tma_warpspecialized.hpp 第 597 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L597)

<a id="args-fe5255a9b83334"></a> `TiledMma`：源 tensor为 `flat_divide(cD_mn, EpilogueTile{})`。 [sm90_epilogue_tma_warpspecialized.hpp 第 658 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L658)

<a id="args-6a2fb8d48b0342"></a> `TiledMma`：源 tensor为 `gC_epi`。 [sm90_epilogue_tma_warpspecialized.hpp 第 460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L460)

<a id="args-808fb6a30993f8"></a> `TiledMma`：源 tensor为 `gC_imag_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 443 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L443)

<a id="args-866b4c2a8c98f8"></a> `TiledMma`：源 tensor为 `gC_real_epi`。 [sm100_epilogue_planar_complex_tma_warpspecialized.hpp 第 442 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L442)

<a id="args-3818c7f31e17b0"></a> `TiledMma`：源 tensor为 `sC_epi`。 [sm90_epilogue_tma_warpspecialized.hpp 第 631 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L631)

<a id="args-a0a0d12fa91af5"></a> `TiledMma`：源 tensor为 `sD_epi`。 [sm90_epilogue_tma_warpspecialized.hpp 第 619 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L619)

<a id="args-d638831f96870b"></a> `TmaParams`：源 tensor为 `sKG_out`。 [kda_fwd_recomp_w_u_mainloop_sm100.hpp 第 487 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L487)

<a id="args-3a99a7b3b8ea02"></a> `TmaParams`：源 tensor为 `sKK_out_pipe_slice`。 [kda_fwd_intra_mainloop_sm100.hpp 第 859 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L859)

<a id="args-2a6b7b7b4aff23"></a> `VLoader`：源 tensor为 `gSFVt`。 [load_v.cuh 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L92)

<a id="args-8b8ad301ff79eb"></a> `VLoader`：源 tensor为 `gVt`。 [load_v.cuh 第 88 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_v.cuh#L88)

<a id="args-95e167ab154d86"></a> `VShape`：源 tensor为 `gA`。 [copy_traits_sm90_tma.hpp 第 1319 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1319)

<a id="args-946122567cbd59"></a> `ValLayout`：源 tensor为 `gS`。 [mixed_dtype_utils.hpp 第 459 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L459)

<a id="args-f0136eb533f9f2"></a> `alignas`：源 tensor为 `sY(_, _, iwarpgroup)`。 [util_kernels.cuh 第 612 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/util_kernels.cuh#L612)

<a id="args-b65026949409ac"></a> `has_decay`：源 tensor为 `sB`。 [kernel_checkpointing_ssu_common.cuh 第 1643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1643)

<a id="args-e3a57f642c9696"></a> `has_decay`：源 tensor为 `sState`。 [kernel_checkpointing_ssu_common.cuh 第 1543 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1543)

<a id="args-834b9ea8abff32"></a> `has_decay`：源 tensor为 `sX`。 [kernel_checkpointing_ssu_common.cuh 第 1586 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1586)

<a id="args-fd787f41260f05"></a> `has_decay`：源 tensor为 `sample_smem_B_n`。 [kernel_checkpointing_ssu_common.cuh 第 1383 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1383)

<a id="args-cdabbc4cfe7cf3"></a> `has_decay`：源 tensor为 `smem_A_ktiled`。 [kernel_checkpointing_ssu_common.cuh 第 1381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1381)

<a id="args-d23f4f0ec0e099"></a> `has_decay`：源 tensor为 `smem_B_half`。 [kernel_checkpointing_ssu_common.cuh 第 922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L922)

<a id="args-62034798b1f74e"></a> `has_decay`：源 tensor为 `smem_B_tiled(_, _, n, _)`。 [kernel_checkpointing_ssu_common.cuh 第 1387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1387)

<a id="args-7a7e244624e050"></a> `has_decay`：源 tensor为 `smem_C_tiled`。 [kernel_checkpointing_ssu_common.cuh 第 917 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L917)

<a id="args-34e2ea6428e82c"></a> `has_decay`：源 tensor为 `smem_old_B_half`。 [kernel_checkpointing_ssu_common.cuh 第 1037 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1037)

<a id="args-bc9e30e43da2f4"></a> `has_decay`：源 tensor为 `smem_old_x_ntile`。 [kernel_checkpointing_ssu_common.cuh 第 1293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1293)

<a id="args-0d908642e7be27"></a> `has_decay`：源 tensor为 `smem_x_trans_ntile`。 [kernel_checkpointing_ssu_common.cuh 第 1265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1265)

<a id="args-2e0dab5b1392f8"></a> `if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000 && __CUDA_ARCH__ < 1200)) &#124;&#124; (defined(__CLION_IDE__) &#124;&#124; defined(__VSCODE_IDE__))`：源 tensor为 `sO_divided(_, _, epi_chunk_idx)`。 [phase1.cuh 第 339 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/phase1.cuh#L339)

[返回partition_S 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
