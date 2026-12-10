# SM90 · 读具名调用的输入（3）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-bf397071372dee"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tSFAcSFA_compact(i), SFA_shape`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `tSFBcSFB_compact(i), SFB_shape`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 659 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L659)

<a id="read-156e01a79538d7"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tSFAcSFA_compact(i), SFA_shape`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `tSFBcSFB_compact(i), SFB_shape`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 679 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L679)

<a id="read-2e2a8abf511f68"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `tSFAcSFA_compact(i), SFA_shape`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `tSFBcSFB_compact(i), SFB_shape`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 661 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L661)

<a id="read-d203ccd8d0f5d5"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `thread_crd, residue_tCcCol`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `cCol(_0{},_0{}), residue_cCol`。 [sm90_visitor_topk_softmax.hpp 第 556 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L556)

<a id="read-2349e19de2fc0d"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `thread_crd, residue_tCcCol`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `cCol(_0{},_0{}), residue_cCol`。 [sm90_visitor_topk_softmax.hpp 第 556 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L556)

<a id="read-89a35243fc4ab4"></a> `elem_less`。逐分量比较逻辑坐标是否位于边界之内。实际传入 `thread_crd, residue_tCcCol`。 逐分量比较逻辑坐标是否位于边界之内。实际传入 `cCol(_0{},_0{}), residue_cCol`。 [sm90_visitor_topk_softmax.hpp 第 556 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L556)

<a id="read-861ab33529334d"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `cT, epi_tile`。 [sm90_visitor_tma_warpspecialized.hpp 第 76 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L76)

<a id="read-0adcaebdafcedd"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `cT, epi_tile`。 [sm90_visitor_tma_warpspecialized.hpp 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L76)

<a id="read-65a6ee0f0ec410"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `cT, epi_tile`。 [sm90_visitor_tma_warpspecialized.hpp 第 75 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L75)

<a id="read-66403d576b2680"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `cT, epi_tile`。 [sm90_visitor_tma_warpspecialized.hpp 第 76 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L76)

<a id="read-2a0c02ff7eb399"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `cT, epi_tile`。 [sm90_visitor_tma_warpspecialized.hpp 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp#L76)

<a id="read-34632ec32f24bd"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 267 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L267)

<a id="read-3a2a83b1967bc5"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 364 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L364)

<a id="read-971d0694f68f50"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 364 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L364)

<a id="read-80f8cec5646907"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 276 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L276)

<a id="read-71466795fbc8ff"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_allreduce_tma_warpspecialized.hpp 第 277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L277)

<a id="read-47cfe93b6549c1"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 364 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L364)

<a id="read-df2840e603a298"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_load_tma_warpspecialized.hpp 第 364 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L364)

<a id="read-7fa2afc02114c4"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 260 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L260)

<a id="read-2b504f1800397b"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 267 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L267)

<a id="read-f6b44b52109f8f"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 300 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L300)

<a id="read-f6b6fb50e615d3"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gAux, args.epi_tile`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 267 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L267)

<a id="read-741b39a45223a3"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD, EpilogueTile{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 397 行等 3 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L397)

<a id="read-1a7abc97a63317"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 455 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L455)

<a id="read-55c9d246b659a0"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 455 行等 4 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L455)

<a id="read-9aead6d9d7590a"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 528 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L528)

<a id="read-a1e8e812a9feb4"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 526 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L526)

<a id="read-9e47e0e568066b"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 455 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L455)

<a id="read-9c8e664ed0259d"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 528 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L528)

<a id="read-1c85c0f899a94c"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 454 行等 4 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L454)

<a id="read-8f3dbf0ff58aff"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_tma_warpspecialized.hpp 第 455 行等 4 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L455)

<a id="read-c794a0a42b98c6"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gC, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `cD_mn, EpilogueTile{}`。 [sm90_epilogue_array_tma_warpspecialized.hpp 第 529 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L529)

<a id="read-d095f483b26dc0"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gD_mc, ReduceTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `pD, ReduceTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gD0, ReduceTile{}`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 241 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L241)

<a id="read-ce70ef964fbdbf"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gOut, args.epi_tile`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `gIdx, args.epi_tile`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `args.cD, args.epi_tile`。 [sm90_visitor_scatter.hpp 第 271 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L271)

<a id="read-ae2c4c99e0ad77"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gY_mn, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sX_epi, EpilogueTile{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sZ_epi, EpilogueTile{}`。 [sm90_ssd_epilogue.hpp 第 375 行等 6 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L375)

<a id="read-949902028ea1b1"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `gdQaccum_, Int<kBlockM * kHeadDim / NumMmaWarpGroups>{}`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 622 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L622)

<a id="read-32da3cb8f1d81c"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `m_offset, BlkSeqQ`。 [load_predicated.hpp 第 118 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_predicated.hpp#L118)

<a id="read-47fb29851faf51"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `make_tensor(frg_input.data(), Int<FragmentSize>{}), Layout<Shape<_2, _2>>{}`。 [sm90_visitor_gated_act.hpp 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L206)

<a id="read-0610b489d15d04"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `sQ, Shape<Int<T::BLOCK_SIZE_M>, _64>{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sKV, Shape<Int<T::PAGE_BLOCK_SIZE>, _64>{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `tma_gO, Shape<Int<T::BLOCK_SIZE_M>, Int<T::HEAD_DIM_V>>{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `tma_gQ, Shape<Int<T::BLOCK_SIZE_M>, Int<T::HEAD_DIM_K>>{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sV, Shape<Int<T::HEAD_DIM_V/2>, Int<T::PAGE_BLOCK_SIZE>>{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sQ, Shape<Int<T::BLOCK_SIZE_M>, Int<T::PAGE_BLOCK_SIZE>>{}`。 [splitkv_mla.cuh 第 205 行等 6 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/splitkv_mla.cuh#L205)

<a id="read-8cffd208d5f485"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `sQqk_curr, tiler_qk`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sKqk_curr, tiler_qk`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sQ_scaled_curr, tiler_qk`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sK_scaled_curr, tiler_qk`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sAqkq_curr, tiler_alpha`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sAlast_curr, tiler_alpha_last`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sQqk_curr, tiler_subchunk_qk`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sKqk_curr, tiler_subchunk_qk`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sAqkq_curr, tiler_subchunk_alpha`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sBeta_curr, tiler_subchunk_beta`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sQK_curr, tiler_acc_qk_kk`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sKK_inv_curr, tiler_acc_qk_kk`。 [mainloop_kda_fwd.hpp 第 1025 行等 12 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1025)

<a id="read-4635e07034c90f"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `tma_params.tma_Q.get_tma_tensor(tma_params.shape_Q)(_, _, s_q_idx), Tile<Int<B_H>, Int<D_Q>>{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `sQ, Tile<Int<B_H>, Int<64>>{}`。 [phase1.cuh 第 88 行等 2 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/phase1.cuh#L88)

<a id="read-02257d4cffe3ac"></a> `flat_divide`。把 tile 内和 tile 间分解后展平 mode。实际传入 `tma_params.tma_Q.get_tma_tensor(tma_params.shape_Q)(_, _, s_q_idx, sched_meta.begin_req_idx), Tile<Int<BLOCK_M>, Int<HEAD_DIM_K>>{}`。 把 tile 内和 tile 间分解后展平 mode。实际传入 `tma_params.tma_Q.get_tma_tensor(tma_params.shape_Q)(_, _, s_q_idx, batch_idx+1), Tile<Int<BLOCK_M>, Int<HEAD_DIM_K>>{}`。 [splitkv_mla.cuh 第 147 行等 2 处](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/splitkv_mla.cuh#L147)

<a id="read-34256a739c0d78"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tVr.layout()`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 249 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L249)

<a id="read-c2bf0a13a15132"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tVr.layout()`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 260 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L260)

<a id="read-2743cfa6ccaafc"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tVr.layout()`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 278 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L278)

<a id="read-7083e1d05303f2"></a> `left_inverse`。为给定 layout 构造左逆，在对应定义域内恢复坐标。实际传入 `tVr.layout()`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 293 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L293)

<a id="read-f27d6a67252517"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum_tiled(_0{}, _, _, _)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 874 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L874)

<a id="read-c85ca60aa2a4a3"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum_tiled(_0{}, _, _, _)`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 841 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L841)

<a id="read-f6d6b041d87bb1"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum_tiled(_0{}, _, _, _)`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 840 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L840)

<a id="read-794495c25272d1"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum_tiled(_0{}, _, _, _)`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 874 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L874)

<a id="read-9207429889b053"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum_tiled(_0{}, _, _, _)`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp 第 840 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L840)

<a id="read-f81361f8e3249a"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 484 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L484)

<a id="read-c1e597abe2efa7"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp 第 534 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L534)

<a id="read-601de4cbb954bc"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum`。 [sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp 第 534 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L534)

<a id="read-4e2e2cb20bd54e"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `accum`。 [sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 484 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L484)

<a id="read-475906dac18645"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `convert_c_layout_to_a_layout(acc.layout(), shape<1>(operand_layout_tv))`。模板选择 `Element`。 [common.hpp 第 129 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/common.hpp#L129)

<a id="read-291150cf8ae9b2"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `partition_fragment_C(sk_thr_mma, sVkv(_, _, _0{}))`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `tOrO`。模板选择 `ElementO`。 按操作数分片的形状构造 fragment。实际传入 `tKKrKK_cv`。模板选择 `InverseType`。 按操作数分片的形状构造 fragment。实际传入 `tKKrKK_cv`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `tQKrQ_wg`。模板选择 `ElementAlpha`。 按操作数分片的形状构造 fragment。实际传入 `tQKrK_wg`。模板选择 `ElementAlpha`。 按操作数分片的形状构造 fragment。实际传入 `tv_layout_bf16_mma_A`。模板选择 `ElementAlpha`。 按操作数分片的形状构造 fragment。实际传入 `tv_layout_bf16_mma_B`。模板选择 `ElementAlpha`。 按操作数分片的形状构造 fragment。实际传入 `tv_layout_bf16_mma_A`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `tv_layout_bf16_mma_A`。模板选择 `float`。 按操作数分片的形状构造 fragment。实际传入 `tv_layout_bf16_mma_B`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `tv_layout_bf16_mma_B`。模板选择 `float`。 按操作数分片的形状构造 fragment。实际传入 `tQKrQK_cv`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `tQKrQK_r_c_cv`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `tKKrKK_r_c_cv`。模板选择 `InverseType`。 按操作数分片的形状构造 fragment。实际传入 `tQKrQK_cv`。模板选择 `InverseType`。 [mainloop_kda_fwd.hpp 第 895 行等 21 处](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L895)

<a id="read-b5427aff948914"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealInternalElementA`。 按操作数分片的形状构造 fragment。实际传入 `tCra_mma_reshaped`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `ElementScale`。 [sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 922 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L922)

<a id="read-0eb5a413f99be6"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealInternalElementA`。 按操作数分片的形状构造 fragment。实际传入 `thread_mma.partition_fragment_A(sS(_,_,Int<0>{}))`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `thread_mma.partition_fragment_A(sZ(_,_,Int<0>{}))`。模板选择 `ElementZero`。 按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `ElementScale`。 按操作数分片的形状构造 fragment。实际传入 `tCrZ`。模板选择 `ElementScale`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 872 行等 6 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L872)

<a id="read-28c30a2269258b"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealSwappedElementA`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 905 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L905)

<a id="read-38b9deeaa586ff"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealSwappedElementA`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 810 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L810)

<a id="read-c48418277d7229"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealSwappedElementA`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 810 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L810)

<a id="read-9f76ecb16b10aa"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealSwappedElementA`。 [sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 815 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L815)

<a id="read-f5f87f86a17295"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealSwappedElementA`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp 第 905 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L905)

<a id="read-b368d91ec8c027"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrA_mma`。模板选择 `RealSwappedElementA`。 按操作数分片的形状构造 fragment。实际传入 `tCrA_load_LDSM_shape`。模板选择 `ElementB`。 按操作数分片的形状构造 fragment。实际传入 `accum`。 [sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp 第 937 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L937)

<a id="read-ca300d6a86586a"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCrB_mma`。模板选择 `Element`。 按操作数分片的形状构造 fragment。实际传入 `tCrB_mma`。模板选择 `ElementAcc`。 [sm90_ssd_gemm_tma_warpspecialized.hpp 第 824 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L824)

<a id="read-b1f322563e10a8"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsB_copy_tile(_,_0{})`。 按操作数分片的形状构造 fragment。实际传入 `tmp_tCsB`。 [sm90_wgmma_transpose.hpp 第 220 行等 7 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L220)

<a id="read-2962a7f1acb870"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsB_copy_tile(_,_0{})`。 按操作数分片的形状构造 fragment。实际传入 `tmp_tCsB`。 [sm90_wgmma_transpose.hpp 第 220 行等 7 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L220)

<a id="read-fd80c9cef7fa0a"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsB_copy_tile(_,_0{})`。 按操作数分片的形状构造 fragment。实际传入 `tmp_tCsB`。 [sm90_wgmma_transpose.hpp 第 220 行等 7 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L220)

<a id="read-84debfe004e188"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsB_copy_tile(_,_0{})`。 按操作数分片的形状构造 fragment。实际传入 `tmp_tCsB`。 [sm90_wgmma_transpose.hpp 第 220 行等 7 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L220)

<a id="read-165ea7f244f87b"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsE`。模板选择 `ElementEMma`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 569 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L569)

<a id="read-4d8b388c80e8b3"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsE`。模板选择 `ElementEMma`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 557 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L557)

<a id="read-29a02cd1d548ac"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsE`。模板选择 `ElementEMma`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 557 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L557)

<a id="read-d5a5d24fe6a0e2"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsE`。模板选择 `ElementEMma`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp 第 558 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L558)

<a id="read-4075bf7dec27e0"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsE`。模板选择 `ElementEMma`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 568 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L568)

<a id="read-dbb96f94a489fc"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsE`。模板选择 `ElementEMma`。 按操作数分片的形状构造 fragment。实际传入 `accum`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 568 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L568)

<a id="read-568c8dcb7eb447"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tCsE`。模板选择 `ElementEMma`。 按操作数分片的形状构造 fragment。实际传入 `accum`。 [sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp 第 568 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L568)

<a id="read-3c7dae0e726594"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tGR_gD(_, _, _, 0, 0)`。 按操作数分片的形状构造 fragment。实际传入 `tGR_gD0(_, _, _, 0, 0)`。 [sm90_allreduce_nvls_warpspecialized.hpp 第 267 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L267)

<a id="read-fde7b37574f7eb"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tLSEsLSE(_, _0{})`。 按操作数分片的形状构造 fragment。实际传入 `tLSEsdPsum(_, _0{})`。 [mainloop_bwd_sm90_tma_gmma_ws.hpp 第 838 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L838)

<a id="read-e1cca036bf8a60"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `tTranssV(_, make_coord(_, _0{}), _0{})`。 [mainloop_fwd_sm90_tma_gmma_ws.hpp 第 725 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L725)

<a id="read-ec1ad24774fedf"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `take<0, 2>(shape(dst))`。模板选择 `ElementSrc`。 [load_predicated.hpp 第 150 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_predicated.hpp#L150)

<a id="read-97e6aab1cfe982"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_copy_VT_s2r.partition_D(sVTma(_, _, 0))`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 245 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L245)

<a id="read-ea63d6941944d9"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_copy_VT_s2r.partition_D(sVTma(_, _, 0))`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 256 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L256)

<a id="read-cf4493aa3dfeac"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_copy_VT_s2r.partition_D(sVTma(_, _, 0))`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 274 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L274)

<a id="read-6b60afd4b99a1d"></a> `make_fragment_like`。按操作数分片的形状构造 fragment。实际传入 `thr_copy_VT_s2r.partition_D(sVTma(_, _, 0))`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 289 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L289)

<a id="read-f5a7263a1e6c44"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gAtt.shape()`。 [smallm_bf16_dim128_static_splitk_kernels.cuh 第 228 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_bf16_dim128_static_splitk_kernels.cuh#L228)

<a id="read-a4f583435183e8"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gAtt.shape()`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh 第 224 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_dynamic_splitk_kernels.cuh#L224)

<a id="read-5b7095459b193e"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gAtt.shape()`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh 第 231 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/dynamic/smallm_fp8_qkpertoken_perhead_vperhead_dim128_dynamic_splitk_kernels.cuh#L231)

<a id="read-00aee617de8171"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gAtt.shape()`。 [smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh 第 237 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qpertoken_perhead_kvpertensor_dim128_static_splitk_kernels.cuh#L237)

<a id="read-f5e0a9aa2b2c16"></a> `make_identity_tensor`。生成保存本元素逻辑坐标的 tensor，供边缘谓词比较。实际传入 `gAtt.shape()`。 [smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh 第 248 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/decode/sm90/static/smallm_fp8_qkpertoken_perhead_vperhead_dim128_static_splitk_kernels.cuh#L248)

[返回SM90 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
