# cudaFuncSetAttribute · 调用时的参数与作用域（4）

为具体 kernel 设置函数属性。动态共享内存 opt-in 只影响具名函数，启动时还要传每 CTA 请求字节。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-70e026908c3266"></a> `ifndef FLASHINFER_NORM_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [norm.cuh 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L141)

<a id="args-f2a62b1dc2d0e4"></a> `ifndef FLASHINFER_POD_CUH_`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [pod.cuh 第 420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L420)

<a id="args-fab7d644b9797a"></a> `ifndef NO_MMA_HGEMM_BIN`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_tn_kernel<              \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn.cu 第 373 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage_tn.cu#L373)

<a id="args-2f751b244d63af"></a> `ifndef NO_MMA_HGEMM_BIN`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4_stages_dsmem_tn_swizzle_kernel<      \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle.cu 第 446 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L446)

<a id="args-40e6321b417931"></a> `ifndef NO_MMA_HGEMM_BIN`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_kernel<               \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage.cu 第 1913 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/basic/hgemm_mma_stage.cu#L1913)

<a id="args-4a797406cb0e5a"></a> `ifndef NO_MMA_HGEMM_BIN`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_swizzle_kernel<       \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_swizzle.cu 第 610 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L610)

<a id="args-3172fb999e1ff0"></a> `ifndef NO_MMA_HGEMM_BIN`：kernel为 `\ hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_tn_swizzle_x2_kernel< \ MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`\ WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`(stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle_x2.cu 第 633 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L633)

<a id="args-4a204cd8dc6de3"></a> `ifndef NO_MMA_HGEMM_BIN`：kernel为 `hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_tn_swizzle_x4_kernel< MMA_M`，属性为 `MMA_N`，值为 `MMA_K`，`MMA_TILE_M`，`MMA_TILE_N`，`WARP_TILE_M`，`WARP_TILE_N`，`WARP_TILE_K`，`A_PAD`，`B_PAD`，`K_STAGE`，`BLOCK_SWIZZLE`，`WARP_SWIZZLE>`，`cudaFuncAttributeMaxDynamicSharedMemorySize`，`98304`。 [hgemm_mma_stage_tn_swizzle_x4.cu 第 704 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L704)

<a id="args-37dd7ba9b7f5bf"></a> `ifndef NO_WGMMA_HGEMM_BIN`：kernel为 `\ hgemm_wgmma_m64n128k16_f16acc_stages_tma_ws_tn_kernel<                 \ WGMMA_M`，属性为 `WGMMA_N`，值为 `WGMMA_K`，`BM`，`BN`，`BK`，`NUM_THREADS`，`\ (stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_max_size`。 [hgemm_wgmma_fp16acc_stages_tn.cu 第 275 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L275)

<a id="args-32302c37f73906"></a> `ifndef NO_WGMMA_HGEMM_BIN`：kernel为 `\ hgemm_wgmma_m64n128k16_stages_tma_ws_tn_kernel<                        \ WGMMA_M`，属性为 `WGMMA_N`，值为 `WGMMA_K`，`BM`，`BN`，`BK`，`NUM_THREADS`，`\ (stages)`，`true>`，`\ cudaFuncAttributeMaxDynamicSharedMemorySize`，`smem_max_size`。 [hgemm_wgmma_fp32acc_stages_tn.cu 第 298 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L298)

<a id="args-3ca6e2a377a8c2"></a> `ifndef SET_SHARED_MEMORY_FOR_TMA & ifndef DISABLE_SM90_FEATURES`：kernel为 `kernel`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `smem_size`。 [launch.cuh 第 69 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/launch.cuh#L69)

<a id="args-bc4c84110739d6"></a> `shared_shared`：kernel为 `coop_copy`，属性为 `cudaFuncAttributeMaxDynamicSharedMemorySize`，值为 `static_cast<int>(shared_memory_bytes)`。 [cooperative_copy.cu 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/ampere/cooperative_copy.cu#L209)

[返回cudaFuncSetAttribute 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
