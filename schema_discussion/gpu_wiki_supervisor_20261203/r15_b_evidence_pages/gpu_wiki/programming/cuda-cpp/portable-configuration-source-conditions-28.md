# PORTABLE · 内核配置如何取值（28）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-816ea7b642e9b"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L742)

<a id="rule-13b5886746acf"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1506)

<a id="rule-bdf4d593c4e6f"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L742)

<a id="rule-920100997e602"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1506)

<a id="rule-6f42738d9588c"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L741)

<a id="rule-674c20d9b672f"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1505)

<a id="rule-30853895dcfc6"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L741)

<a id="rule-eceedc032a60b"></a> `::compute_source_needed_`。分支 `条件分支 (kPartitionsK > 1)`。tile 配置 `tile_row_offset` 取 `Base::SharedStorage::StorageShape::kRow / PartitionsK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L1505)

<a id="rule-bbd908d9f23e7"></a> `::compute_source_not_needed_`。块配置 `kAccumBlockN` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L281)

<a id="rule-3584cc7662dfc"></a> `::compute_source_not_needed_`。块配置 `kAccumBlockN` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L281)

<a id="rule-315c6a0c14dcd"></a> `::compute_source_not_needed_`。块配置 `kAccumBlockN` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L281)

<a id="rule-16982f5b30660"></a> `::compute_source_not_needed_`。块配置 `kBlockM` 取 `WarpShape::kM / kThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L284)

<a id="rule-dcde082dd9138"></a> `::compute_source_not_needed_`。块配置 `kBlockM` 取 `WarpShape::kM / kThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L284)

<a id="rule-03496afb20767"></a> `::compute_source_not_needed_`。块配置 `kBlockM` 取 `WarpShape::kM / kThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L284)

<a id="rule-9c792eaf27ef3"></a> `::compute_source_not_needed_`。线程数 `kThreadsM` 取 `8`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L282)

<a id="rule-bda415ef1e8e0"></a> `::compute_source_not_needed_`。线程数 `kThreadsM` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L282)

<a id="rule-9ee34e13c4634"></a> `::compute_source_not_needed_`。线程数 `kThreadsM` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L282)

<a id="rule-456a56f8b5f71"></a> `::compute_source_not_needed_`。线程数 `kThreadsN` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L283)

<a id="rule-a16034d91e51f"></a> `::compute_source_not_needed_`。线程数 `kThreadsN` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L283)

<a id="rule-0f77bb852db27"></a> `::compute_source_not_needed_`。线程数 `kThreadsN` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L283)

<a id="rule-9d79218072129"></a> `::configure_async_kernel`。尺寸 `tile_size` 取 `block_threads * ipt`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L270)

<a id="rule-bb4d3d8facd29"></a> `::configure_async_kernel`。尺寸 `tile_size` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L232)

<a id="rule-6d38544b5cfc5"></a> `::consumer_func_horizontal`。分支 `编译分支 FLASHINFER_MAMBA_ENABLE_SM90`。线程布局 `itemsPerThread` 取 `colsPerStage / lanesPerRow`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L908)

<a id="rule-52a8a1c57f5db"></a> `::consumer_func_vertical`。缩放项 `scaleState` 取 `!std::is_same_v<state_scale_t, void>`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_stp.cuh#L469)

<a id="rule-b545c19b22bb7"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L224)

<a id="rule-1d1fc2841ee9b"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L289)

<a id="rule-2f1b806db7616"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L224)

<a id="rule-0145496a9c90d"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L289)

<a id="rule-049ed79ea3952"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L224)

<a id="rule-8968e254ec7d6"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L289)

<a id="rule-d113e1c1d2908"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L224)

<a id="rule-bfb4e11e0b6d5"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L289)

<a id="rule-e82dea049b8ef"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L224)

<a id="rule-585e4f14cae70"></a> `::convert`。缩放项 `hi_scale` 取 `0x2C002C00`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L289)

<a id="rule-dd3f776b67ce5"></a> `::convert_dKV`。块配置 `kBlockN` 取 `Kernel_traits::kBlockN`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L291)

<a id="rule-67cf077aecf8c"></a> `::convert_dKV`。块配置 `n_block` 取 `blockIdx.x`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L283)

<a id="rule-850a7e0544ad3"></a> `::convert_dQ`。块配置 `kBlockM` 取 `Kernel_traits::kBlockM`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L201)

<a id="rule-3993d8074a4c4"></a> `::convert_dQ`。块配置 `m_block` 取 `blockIdx.x`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_preprocess_kernel.h#L193)

<a id="rule-a11631b285957"></a> `::convert_layout_acc_Aregs`。几何形状 `mma_shape_K` 取 `get<2>(typename MMA_traits::Shape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/utils.h#L204)

<a id="rule-cb00740773947"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `TILE_M * TILE_K * sizeof(ElementA)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L264)

<a id="rule-d14bee335ec5d"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `TILE_N * TILE_K * sizeof(ElementB)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L265)

<a id="rule-6251096f93140"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。块配置 `BLOCK_SIZE` 取 `TILE_M == 64 ? 256 : 384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L270)

<a id="rule-086d66e4ef403"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。缩放项 `IS_UNIFORM_SCALE_B` 取 `ScaleGranNB % TILE_N == 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L268)

<a id="rule-2b465410d7cfc"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。缩放项 `ScaleGranKA` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L259)

<a id="rule-9f92a34c71dd6"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。缩放项 `ScaleGranKB` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L261)

<a id="rule-1bb6fe30ea673"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。缩放项 `ScaleGranMA` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L258)

<a id="rule-1fd6c6d5f49e4"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。缩放项 `ScaleGranNB` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L260)

<a id="rule-8cb22afa86ce4"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))，条件分支 (LayoutD == Layout::RowMajor)`。tile 配置 `int4_per_tile_line` 取 `TILE_N * sizeof(ElementD) / sizeof(int4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L556)

<a id="rule-ec1a547599849"></a> `::cooperative_1x128_by_128x128_fp8_gemm_kernel`。分支 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))，条件分支 (LayoutD == Layout::RowMajor)`。warp 数 `num_warps` 取 `BLOCK_SIZE / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L560)

<a id="rule-a73c4410ae221"></a> `::cooperative_gemm_no_predication`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L335)

<a id="rule-ab5670b239049"></a> `::cooperative_gemm_no_predication`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L316)

<a id="rule-bd86589914d3d"></a> `::cooperative_gemm_no_predication`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L335)

<a id="rule-c96a001bae34e"></a> `::cooperative_gemm_predication`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/algorithm/cooperative_gemm.hpp#L223)

<a id="rule-95a4d58a64c2e"></a> `::cooperative_gemm_predication`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/cooperative_gemm.hpp#L204)

<a id="rule-edca9f5bfc7b5"></a> `::cooperative_gemm_predication`。块配置 `K_BLOCK_MAX` 取 `size<2>(tCrA)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/cooperative_gemm.hpp#L223)

<a id="rule-e8dad6e975236"></a> `::copy`。块配置 `BLOCK_INNER_ATOM` 取 `get_inner_block_atom_size<BLOCK_INNER, kSwizzleMode, dtype_t>()`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/common/tma_copy.cuh#L25)

<a id="rule-484f9dd969233"></a> `::copyHeadsAsync`。warp 配置 `maxNbHeadsPerWarp` 取 `exactDiv(maxNbCopiedHeads, nbWarps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L166)

<a id="rule-135fab13c84a2"></a> `::copyPartialHeadsAsync`。warp 配置 `partsPerWarpInst` 取 `exactDiv(grainBytesSmem * warp_size, partBytes)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L131)

<a id="rule-e3145ec1db9c0"></a> `::copyPartialHeadsAsync`。warp 配置 `warpLdBytes` 取 `partBytes * maxNbCopiedHeads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mhaUtils.cuh#L119)

<a id="rule-fdadb68e8b0bb"></a> `::count_and_build_indices_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)`。tile 配置 `kTileM` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L470)

<a id="rule-bcb87c2ce160c"></a> `::count_and_build_indices_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)`。tile 配置 `kTileM` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L477)

<a id="rule-5b66304adfa7b"></a> `::count_and_build_indices_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L484)

<a id="rule-18163890a0543"></a> `::count_and_build_indices_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L491)

<a id="rule-295b78ab609a5"></a> `::count_and_build_indices_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 64)`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L498)

<a id="rule-a5544f762641a"></a> `::count_and_build_indices_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L505)

<a id="rule-2bb24f0802cbf"></a> `::count_and_build_indices_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L519)

<a id="rule-7891f4ddf50f2"></a> `::count_and_build_indices_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L512)

<a id="rule-f1aa96ac418a2"></a> `::count_and_build_indices_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/cp_async/count.cu#L526)

<a id="rule-00ba385356de1"></a> `::count_and_gather_async`。tile 配置 `kTileK` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L561)

<a id="rule-ee270b937c367"></a> `::count_and_gather_async`。tile 配置 `kTileN` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L560)

<a id="rule-71948cd1d0c54"></a> `::count_and_gather_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)`。tile 配置 `kTileM` 取 `8`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L566)

<a id="rule-02ad2ae91fd04"></a> `::count_and_gather_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)`。tile 配置 `kTileM` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L574)

<a id="rule-0f6bfca46da75"></a> `::count_and_gather_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L582)

<a id="rule-bd20b0080e5ac"></a> `::count_and_gather_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L590)

<a id="rule-cfc47db923355"></a> `::count_and_gather_async`。分支 `条件分支 (num_seq_per_group_avg <= 8)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 16)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 32)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 48)，前项的 else 分支，条件分支 (num_seq_per_group_avg <= 64)`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L598)

<a id="rule-dd8e06965fa77"></a> `::count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kDownTileK` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L601)

<a id="rule-838c74b82c02d"></a> `::count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L623)

<a id="rule-d319c9445317b"></a> `::count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L615)

<a id="rule-ed9245776d3da"></a> `::count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `48`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L631)

<a id="rule-4e28f4ab6b61c"></a> `::count_and_gather_async`。分支 `该源位置选中的条件分支`。tile 配置 `kTileM` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/count_and_gather.cu#L639)

<a id="rule-cb5cc668e9ce2"></a> `::cp_async_state_cooperative`。线程数 `num_threads` 取 `NUM_WARPS * warpSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_simple.cuh#L111)

<a id="rule-366f77943084d"></a> `::cum_sum`。分支 `编译分支 FLASHINFER_TOPK_CLUSTERS_CUH_`。warp 配置 `warp_idx` 取 `threadIdx.x / 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/fast_topk_clusters_exact.cuh#L35)

<a id="rule-24a67234245de"></a> `::cutlass_scaled_fp4_mm_sm100a`。对齐要求 `alignment` 取 `32`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L240)

<a id="rule-8dd822ffe7cd1"></a> `::cvt_warp_fp8_to_fp4`。分支 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000)`。线程数 `CVT_NUM_THREADS_PER_SF` 取 `SF_VEC_SIZE / CVT_ELTS_PER_THREAD`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L794)

<a id="rule-44024c7cf3bac"></a> `::decode`。tile 配置 `TILE_N_1` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L929)

<a id="rule-f5cce0b842bdf"></a> `::decode`。尺寸 `REDUCTION_MEM_SIZE` 取 `128 * 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L928)

<a id="rule-1d4a239d11f3a"></a> `::decode`。数量 `NUM_DECODE_KERNELS` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L940)

<a id="rule-fe25724e3c2d2"></a> `::decode`。线程数 `NUM_THREADS` 取 `384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L931)

<a id="rule-fd93c6d3662fe"></a> `::deepseek_v3_topk_kernel`。warp 数 `NumWarps` 取 `MaxNumExperts / WARP_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L46)

<a id="rule-a6f987636438d"></a> `::deepseek_v3_topk_kernel`。分支 `条件分支 (UseGroups)，前项的 else 分支，条件分支 (MaxNumExperts > MaxNumExpertsUnit)`。warp 数 `NumExpertWarps` 取 `(MaxNumExperts - 1) / MaxNumExpertsUnit + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L152)

<a id="rule-13faa250ea9b8"></a> `::deepseek_v3_topk_kernel`。分支 `条件分支 (UseGroups)，前项的 else 分支，条件分支 (MaxNumExperts > MaxNumExpertsUnit)，条件分支 (warpIdx == 0)`。线程布局 `NumInterTopKPerThread` 取 `(NumInterTopK * NumExpertWarps - 1) / WARP_SIZE + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/noAuxTcKernels.cu#L175)

<a id="rule-895d7b798808e"></a> `::dequantFP8Kernel`。线程布局 `DEQUANT_ELEM_PER_THREAD` 取 `128 / sizeof_bits<InputType>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2562)

<a id="rule-0871f298ea634"></a> `::device_copy`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/util/device_copy.h#L76)

<a id="rule-cac36a3eb9f63"></a> `::device_copy`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/common/dist_gemm_helpers.h#L156)

<a id="rule-e0942869e0616"></a> `::device_copy`。线程数 `NumThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L156)

<a id="rule-02ad54b96d371"></a> `::dispatch`。MMA 组织 `kNumMaxTopK` 取 `11`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L402)

<a id="rule-3672159b3068b"></a> `::dispatch`。MMA 组织 `kNumMaxTopK` 取 `9`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L639)

<a id="rule-e45de8086afbe"></a> `::dispatch`。warp 数 `kNumDispatchRDMASenderWarps` 取 `7`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L1288)

<a id="rule-13515673a809a"></a> `::dispatch`。warp 配置 `kNumTMABytesPerWarp` 取 `16384`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ht.cu#L1289)

<a id="rule-215c9f6ce78c1"></a> `::dispatch`。参与组或分组 `kNumMaxWarpGroups` 取 `32`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/low_latency.cu#L445)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
