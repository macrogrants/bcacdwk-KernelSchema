# __shfl_down_sync · 调用时的参数与作用域

在参与 mask 和 width 指定的分区内从较高 lane取寄存器值。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-cac6ce6070e9ec"></a> mask为 `0xffffffff`，本 lane 的值为 `sum`，delta 或异或掩码为 `off`。 [moe_bgmv_impl.cuh 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L161)

<a id="args-a04d68b6abf073"></a> mask为 `UINT32_MAX`，本 lane 的值为 `local_max`，delta 或异或掩码为 `offset`。 [ssu_mtp_common.cuh 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/ssu_mtp_common.cuh#L192)

<a id="args-b72085c593c8e7"></a> mask为 `mask`，本 lane 的值为 `data`，delta 或异或掩码为 `i`。 [warp_shuffle.pass.cpp 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L108)

<a id="args-340023205bdb21"></a> mask为 `mask`，本 lane 的值为 `data`，delta 或异或掩码为 `i`，可选 width为 `Value`。 [warp_shuffle.pass.cpp 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L35)

<a id="args-f08920724b14a2"></a> mask为 `mask2`，本 lane 的值为 `data`，delta 或异或掩码为 `i`，可选 width为 `Value`。 [warp_shuffle.pass.cpp 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/warp_shuffle.pass.cpp#L46)

<a id="args-1427538575bd7d"></a> `AsyncHorizontalStorage`：mask为 `UINT32_MAX`，本 lane 的值为 `out_value`，delta 或异或掩码为 `offset`。 [kernel_selective_state_update_mtp_async_horizontal.cuh 第 266 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L266)

<a id="args-695435d84548cc"></a> `Bf16x8`：mask为 `0xffffffffu`，本 lane 的值为 `v`，delta 或异或掩码为 `offset`。 [mhc_pre_big_fuse.cu 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L58)

<a id="args-2a07b056338635"></a> `BlockScaleColHelper`：mask为 `0xffffffff`，本 lane 的值为 `sf`，delta 或异或掩码为 `offset`。 [ln_silu_headers.cuh 第 1736 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1736)

<a id="args-ecbba21ccc1bd9"></a> `BlockScaleRowHelper`：mask为 `0xffffffff`，本 lane 的值为 `sf`，delta 或异或掩码为 `offset`。 [ln_silu_headers.cuh 第 1615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1615)

<a id="args-a043301c9f79cc"></a> `ConsumerStoreCallbacks`：mask为 `0xFFFFFFFF`，本 lane 的值为 `frg_shfl`，delta 或异或掩码为 `lane_layout_MN(_0{},reduction_cols)`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1885 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1885)

<a id="args-e694b8f9df27fa"></a> `ConsumerStoreCallbacks`：mask为 `0xFFFFFFFF`，本 lane 的值为 `frg_shfl`，delta 或异或掩码为 `lane_layout_MN(reduction_rows, _0{})`。 [sm90_visitor_store_tma_warpspecialized.hpp 第 1369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1369)

<a id="args-19dd6de80d6eb6"></a> `Fp8Gemm`：mask为 `0xFFFFFFFF`，本 lane 的值为 `float(value)`，delta 或异或掩码为 `offset`。 [fp8_blockscale_gemm_kernel.cuh 第 824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L824)

<a id="args-23c578a7c1dff6"></a> `FragmentShuffler`：mask为 `0xFFFFFFFF`，本 lane 的值为 `src_ptr[0]`，delta 或异或掩码为 `delta_down_`。 [mma_mixed_input_tensor_op.h 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L175)

<a id="args-7adad79b1d6e6f"></a> `FragmentShuffler`：mask为 `0xFFFFFFFF`，本 lane 的值为 `src_ptr[1]`，delta 或异或掩码为 `delta_down_`。 [mma_mixed_input_tensor_op.h 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L177)

<a id="args-ae68e3953a42b0"></a> `GroupStorageHorizontal`：mask为 `UINT32_MAX`，本 lane 的值为 `out_value`，delta 或异或掩码为 `offset`。 [kernel_selective_state_update_mtp_horizontal.cuh 第 342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L342)

<a id="args-6418be20b50acf"></a> `PrepareSortOp`：mask为 `0xffffffff`，本 lane 的值为 `cur_cu_seqlen`，delta 或异或掩码为 `1`。 [flash_prepare_scheduler.cu 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L87)

<a id="args-75d352c02bcb6b"></a> `PrepareSortOp`：mask为 `0xffffffff`，本 lane 的值为 `cur_cu_seqlen_new`，delta 或异或掩码为 `1`。 [flash_prepare_scheduler.cu 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L112)

<a id="args-517fe330ee13cd"></a> `PrepareSortOp`：mask为 `0xffffffff`，本 lane 的值为 `total_blocks`，delta 或异或掩码为 `i`。 [flash_prepare_scheduler.cu 第 150 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_prepare_scheduler.cu#L150)

<a id="args-62c3a719206a86"></a> `RadixDeterministicCollectScratch`：mask为 `0xffffffff`，本 lane 的值为 `my_eq_count`，delta 或异或掩码为 `offset`。 [topk.cuh 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L809)

<a id="args-083564653b6173"></a> `RadixDeterministicCollectScratch`：mask为 `0xffffffff`，本 lane 的值为 `my_gt_count`，delta 或异或掩码为 `offset`。 [topk.cuh 第 807 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L807)

<a id="args-6111c5c62101f0"></a> `SharedStorageHorizontal`：mask为 `UINT32_MAX`，本 lane 的值为 `out_value`，delta 或异或掩码为 `16`。 [kernel_selective_state_update_stp.cuh 第 1167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1167)

<a id="args-5dede69b2f25f4"></a> `SharedStorageHorizontal`：mask为 `UINT32_MAX`，本 lane 的值为 `out_value`，delta 或异或掩码为 `8`。 [kernel_selective_state_update_stp.cuh 第 1169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L1169)

<a id="args-5cd15ad0a563e3"></a> `SimpleStorage`：mask为 `UINT32_MAX`，本 lane 的值为 `out_value`，delta 或异或掩码为 `offset`。 [kernel_selective_state_update_mtp_simple.cuh 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L425)

<a id="args-3b31458d3b34ad"></a> `Sum`：mask为 `mask`，本 lane 的值为 `max_val`，delta 或异或掩码为 `delta`。 [ln_silu_headers.cuh 第 489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L489)

<a id="args-c23f5c5016b899"></a> `Sum`：mask为 `uint32_t(-1)`，本 lane 的值为 `x`，delta 或异或掩码为 `idx`。 [ln_silu_headers.cuh 第 433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L433)

<a id="args-eef5cd59534a47"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k`，delta 或异或掩码为 `delta`。 [sm90_visitor_topk_softmax.hpp 第 439 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L439)

<a id="args-5c7e9a91f158d1"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k_[i]`，delta 或异或掩码为 `delta`。 [sm90_visitor_topk_softmax.hpp 第 458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L458)

<a id="args-503497396bc481"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k_arr[0]`，delta 或异或掩码为 `delta`。 [sm90_visitor_topk_softmax.hpp 第 449 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L449)

<a id="args-1e75ce7c86a68f"></a> `TopKResult`：mask为 `0xFFFFFFFF`，本 lane 的值为 `top_k_arr[1]`，delta 或异或掩码为 `delta`。 [sm90_visitor_topk_softmax.hpp 第 450 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_topk_softmax.hpp#L450)

<a id="args-1c67cde4f02c9b"></a> `WorkTileInfo`：mask为 `0xffffffff`，本 lane 的值为 `cur_cu_seqlen`，delta 或异或掩码为 `1`。 [tile_scheduler.hpp 第 611 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L611)

<a id="args-da7e36df7b69bc"></a> `alignas`：mask为 `UINT32_MAX`，本 lane 的值为 `val`，delta 或异或掩码为 `s`。 [common.cuh 第 73 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/common.cuh#L73)

<a id="args-0625d1afd450df"></a> `ifndef FLASHINFER_TOPK_CLUSTERS_CUH_`：mask为 `0xffffffff`，本 lane 的值为 `val`，delta 或异或掩码为 `i`，可选 width为 `32`。 [fast_topk_clusters_exact.cuh 第 26 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L26)

<a id="args-85f454245236fd"></a> `redux_abs_max_nan_propagation_sync_warp`：mask为 `0xffffffff`，本 lane 的值为 `abs_max`，delta 或异或掩码为 `offset`，可选 width为 `shuffle_width`。 [functional.h 第 1058 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L1058)

<a id="args-8bfbb0e7290487"></a> `redux_abs_max_nan_propagation_sync_warp_t0t15_t16t31`：mask为 `0xffffffff`，本 lane 的值为 `abs_max`，delta 或异或掩码为 `offset`，可选 width为 `shuffle_width`。 [functional.h 第 1095 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L1095)

<a id="args-d6c9bf7a11fd9f"></a> `traits_vec_t`：mask为 `0xFFFFFFFF`，本 lane 的值为 `x`，delta 或异或掩码为 `ioffset`。 [utils.cuh 第 354 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L354)

[返回__shfl_down_sync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
