# PORTABLE · 内核配置如何取值（94）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-58f44a4c6ff26"></a> `UIDs`。块配置 `BLOCK_TABLES_V_UID` 取 `202`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/decode.py#L43)

<a id="rule-42e10d415f7e8"></a> `UIDs`。块配置 `BLOCK_TABLES_V_UID` 取 `202`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L54)

<a id="rule-93c8c8df6c287"></a> `UIDs`。缩放项 `A_SCALE_UID` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2094)

<a id="rule-ee5ba9cba3105"></a> `UIDs`。缩放项 `BLOCK_DESCALE_A_UID` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2092)

<a id="rule-828b9693e2b81"></a> `UIDs`。缩放项 `BLOCK_DESCALE_B_UID` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2093)

<a id="rule-93adaa2ff7e58"></a> `UIDs`。缩放项 `B_SCALE_UID` 取 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2095)

<a id="rule-00abf6b295a14"></a> `UIDs`。缩放项 `K_SCALE_UID` 取 `151`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L66)

<a id="rule-a062d81eecaf9"></a> `UIDs`。缩放项 `O_SCALE_UID` 取 `155`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L70)

<a id="rule-b6ce859447e68"></a> `UIDs`。缩放项 `Q_SCALE_UID` 取 `150`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L65)

<a id="rule-2e7965463048d"></a> `UIDs`。缩放项 `S_DESCALE_UID` 取 `154`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L69)

<a id="rule-88baa89be03db"></a> `UIDs`。缩放项 `S_SCALE_UID` 取 `153`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L68)

<a id="rule-48399443a979d"></a> `UIDs`。缩放项 `V_SCALE_UID` 取 `152`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L67)

<a id="rule-ee86617acfa5b"></a> `VariableBlockSparseAttentionWrapper.run`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sparse.py#L1101)

<a id="rule-e88f38041f0ed"></a> `VariableBlockSparseAttentionWrapper.run`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(q.size(-1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sparse.py#L1099)

<a id="rule-18955e0c03d22"></a> `VisitorAuxLoad`。流水级数 `Stages` 取 `ThreadMap::Stages`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L220)

<a id="rule-511df38b49a2c"></a> `VisitorAuxLoad`。流水级数 `Stages` 取 `ThreadMap::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L232)

<a id="rule-337c88401d289"></a> `VisitorAuxLoad`。流水级数 `Stages` 取 `ThreadMap::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L232)

<a id="rule-314f1e48cb996"></a> `VisitorAuxLoad`。流水级数 `Stages` 取 `ThreadMap::Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_load.hpp#L232)

<a id="rule-f9f0a3d234f34"></a> `WSHGEMMTraits::epilog`。流水级数 `kEpilogStages` 取 `size<3>(r2s_tCsC)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L318)

<a id="rule-eabf9983cd96e"></a> `WSHGEMMTraits::main_loop`。数量 `kNumInnerStage` 取 `size<2>(tArA)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L246)

<a id="rule-674421a0ff0d8"></a> `WSHGEMMTraits::main_loop`。数量 `kNumIterationK` 取 `get<2>(args.tile_shape)`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L245)

<a id="rule-48a61bc8f2282"></a> `WarpExchangeShfl::namespace`。warp 配置 `IS_ARCH_WARP` 取 `LOGICAL_WARP_THREADS == warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_shfl.cuh#L35)

<a id="rule-97774eb48b156"></a> `WarpExchangeSmem::namespace`。tile 配置 `ITEMS_PER_TILE` 取 `ITEMS_PER_THREAD * LOGICAL_WARP_THREADS + 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_smem.cuh#L37)

<a id="rule-62e10f67c78f7"></a> `WarpExchangeSmem::namespace`。warp 配置 `IS_ARCH_WARP` 取 `LOGICAL_WARP_THREADS == warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_smem.cuh#L39)

<a id="rule-86ba295846058"></a> `WarpLoad`。warp 配置 `IS_ARCH_WARP` 取 `LOGICAL_WARP_THREADS == detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_load.cuh#L202)

<a id="rule-dca0238c5cc69"></a> `WarpMergeSort`。warp 配置 `IS_ARCH_WARP` 取 `LOGICAL_WARP_THREADS == detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_merge_sort.cuh#L110)

<a id="rule-2aaa171acf24b"></a> `WarpMergeSort`。尺寸 `TILE_SIZE` 取 `ITEMS_PER_THREAD * LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_merge_sort.cuh#L112)

<a id="rule-23e71b164c28d"></a> `WarpReduce`。warp 配置 `is_full_warp` 取 `(LogicalWarpThreads == detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_reduce.cuh#L136)

<a id="rule-ec10fe7143d77"></a> `WarpReduceShfl::namespace`。warp 数 `LOGICAL_WARPS` 取 `warp_threads / LOGICAL_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_shfl.cuh#L107)

<a id="rule-01fbe2b8cc8ff"></a> `WarpReduceShfl::namespace`。warp 配置 `IS_ARCH_WARP` 取 `(LOGICAL_WARP_THREADS == warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_shfl.cuh#L101)

<a id="rule-95a287d55e975"></a> `WarpReduceSmem::namespace`。warp 配置 `IS_ARCH_WARP` 取 `(LOGICAL_WARP_THREADS == warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_smem.cuh#L54)

<a id="rule-0e615f1b62acb"></a> `WarpReduceSmem::namespace`。warp 配置 `WARP_SMEM_ELEMENTS` 取 `LOGICAL_WARP_THREADS + HALF_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_smem.cuh#L66)

<a id="rule-869878e65c6ad"></a> `WarpReduceSmem::namespace`。线程数 `HALF_WARP_THREADS` 取 `1 << (STEPS - 1)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_smem.cuh#L63)

<a id="rule-0c46c37bf9c25"></a> `WarpScan`。warp 配置 `IS_ARCH_WARP` 取 `(LOGICAL_WARP_THREADS == detail::warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_scan.cuh#L148)

<a id="rule-5a1dd0af881f8"></a> `WarpScanShfl::namespace`。warp 配置 `IS_ARCH_WARP` 取 `(LOGICAL_WARP_THREADS == warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_scan_shfl.cuh#L58)

<a id="rule-b6fafd70cf89b"></a> `WarpScanSmem::namespace`。warp 配置 `IS_ARCH_WARP` 取 `(LOGICAL_WARP_THREADS == warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_scan_smem.cuh#L56)

<a id="rule-48351ca0ffa4a"></a> `WarpScanSmem::namespace`。warp 配置 `WARP_SMEM_ELEMENTS` 取 `LOGICAL_WARP_THREADS + HALF_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_scan_smem.cuh#L65)

<a id="rule-7ba4dc6f56189"></a> `WarpScanSmem::namespace`。线程数 `HALF_WARP_THREADS` 取 `1 << (STEPS - 1)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_scan_smem.cuh#L62)

<a id="rule-2ffbfbca92bc1"></a> `WarpStore`。warp 配置 `IS_ARCH_WARP` 取 `LOGICAL_WARP_THREADS == detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_store.cuh#L212)

<a id="rule-8f0c04ef50b2c"></a> `Workspace`。计数 `kNumMaxGridSyncCounters` 取 `4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mega_moe.cuh#L119)

<a id="rule-ea8c5ec4750f0"></a> `Workspace::get_num_bytes`。屏障 `kNumBarrierSignalBytes` 取 `32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mega_moe.cuh#L55)

<a id="rule-4dafe78766dd8"></a> `_Byte_holder`。分支 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_UTILS_CUH`。块配置 `__blocks_per_chunk` 取 `_ChunkSize / _BlockSize`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/utils.cuh#L96)

<a id="rule-87460aa86ce16"></a> `_Byte_holder`。分支 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_UTILS_CUH`。块配置 `__num_blocks` 取 `_UseTailBlock ? _KeySize / _BlockSize : __num_chunks * __blocks_per_chunk`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/utils.cuh#L99)

<a id="rule-caccadabc654d"></a> `_Byte_holder<_KeySize, _ChunkSize, _BlockSize, _UseTailBlock, _BlockT, false, true>`。分支 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_UTILS_CUH`。块配置 `__blocks_per_chunk` 取 `_ChunkSize / _BlockSize`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/utils.cuh#L116)

<a id="rule-271f70ca4ab86"></a> `_Byte_holder<_KeySize, _ChunkSize, _BlockSize, _UseTailBlock, _BlockT, false, true>`。分支 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_UTILS_CUH`。块配置 `__num_blocks` 取 `_UseTailBlock ? _KeySize / _BlockSize : __num_chunks * __blocks_per_chunk`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/utils.cuh#L119)

<a id="rule-3044d18d34c65"></a> `_Byte_holder<_KeySize, _ChunkSize, _BlockSize, _UseTailBlock, _BlockT, true, false>`。分支 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_UTILS_CUH`。块配置 `__blocks_per_chunk` 取 `_ChunkSize / _BlockSize`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/utils.cuh#L135)

<a id="rule-4e78bdd18d74b"></a> `_Byte_holder<_KeySize, _ChunkSize, _BlockSize, _UseTailBlock, _BlockT, true, false>`。分支 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_UTILS_CUH`。块配置 `__num_blocks` 取 `_UseTailBlock ? _KeySize / _BlockSize : __num_chunks * __blocks_per_chunk`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/utils.cuh#L138)

<a id="rule-73f15731e4742"></a> `_CCCL_DECLSPEC_EMPTY_BASES`。步幅 `has_static_stride` 取 `detail::is_compile_time_value<StrideHolder>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/strided_iterator.h#L86)

<a id="rule-1c77aa6352a66"></a> `_CCCL_TYPE_VISIBILITY_DEFAULT`。分支 `编译分支 _CUDA_STD___TYPE_TRAITS_ALIGNMENT_OF_H`。对齐要求 `alignment_of_v` 取 `alignof(_Tp)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__type_traits/alignment_of.h#L35)

<a id="rule-0a163d088ae9e"></a> `_CUDNN_UIDs`。缩放项 `TOKEN_SCALE_FACTOR` 取 `25`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L58)

<a id="rule-456f1f83a9425"></a> `_CUDNN_UIDs`。缩放项 `WEIGHT_SCALE_FACTOR` 取 `26`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L59)

<a id="rule-9cb1e5ea0c461"></a> `_Kernel.kernel`。tile 配置 `mma_tiler` 取 `(M, N, K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L99)

<a id="rule-f84c57b892b35"></a> `_TempStorage`。块配置 `blockId` 取 `(blockIdx.y * gridDim.x) + blockIdx.x`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L609)

<a id="rule-cf182b5222bfe"></a> `_WsSsF16Kernel.kernel`。tile 配置 `mma_tiler` 取 `(M, N, K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L268)

<a id="rule-c9c0592a7ce42"></a> `_WsSsF16Kernel.kernel`。分支 `warp_idx == cutlass.Int32(0)`。缩放项 `scale` 取 `0 if ks == 0 else 1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L349)

<a id="rule-238870ee8b57f"></a> `_WsSsTf32CollectorKernel.kernel`。tile 配置 `mma_tiler` 取 `(M, N, K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L441)

<a id="rule-e6e6a8edab301"></a> `_WsSsTf32Kernel.kernel`。tile 配置 `mma_tiler` 取 `(M, N, K)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L122)

<a id="rule-20e5060ea7c9e"></a> `_WsSsTf32Kernel.kernel`。分支 `warp_idx == cutlass.Int32(0)`。缩放项 `scale` 取 `0 if ks == 0 else 1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L182)

<a id="rule-ee64d472bc889"></a> `__attribute__`。分支 `编译分支 __CUDACC__`。warp 大小 `kLOG2_WARP_SIZE` 取 `5U`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L371)

<a id="rule-ae3c85dbfb96e"></a> `__attribute__`。分支 `编译分支 __CUDACC__`。warp 大小 `kWARP_SIZE` 取 `32U`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L370)

<a id="rule-c52b9cfa190e1"></a> `__hyperloglog_impl`。分支 `编译分支 _CUDAX___CUCO___HYPERLOGLOG_IMPL_CUH`。线程布局 `__thread_scope` 取 `_Scope`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hyperloglog/hyperloglog_impl.cuh#L89)

<a id="rule-6585efd9f3085"></a> `__hyperloglog_impl::__clear_async`。分支 `编译分支 _CUDAX___CUCO___HYPERLOGLOG_IMPL_CUH`。块配置 `__block_size` 取 `1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hyperloglog/hyperloglog_impl.cuh#L154)

<a id="rule-072c8fb1e6ebb"></a> `__hyperloglog_impl::__merge_async`。分支 `编译分支 _CUDAX___CUCO___HYPERLOGLOG_IMPL_CUH`。块配置 `__block_size` 取 `1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hyperloglog/hyperloglog_impl.cuh#L370)

<a id="rule-0fbeec2b0217f"></a> `__shared_memory_accessor`。分支 `编译分支 _CUDA___MDSPAN_SHARED_MEMORY_ACCESSOR_H`。共享内存配置 `is_shared_memory_accessor_v` 取 `false`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/shared_memory_accessor.h#L55)

<a id="rule-bd66d46db07bf"></a> `_abs_indices2indices_in_kvcache`。块配置 `block_offset` 取 `safe % block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L421)

<a id="rule-bab29edfc8110"></a> `_allgather`。分支 `mode.name.startswith('FUSED_')；x_out is None`。几何形状 `x_out_shape` 取 `[x_in.shape[0] * handler.para_info.dp_size, *x_in.shape[1:]]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1195)

<a id="rule-82410bb9b1c8b"></a> `_allocate_nccl_tensor`。分支 `morder == 'F'；len(shape) > 0`。步幅 `strides` 取 `[1]`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/interop/torch.py#L198)

<a id="rule-b9164e7cb4153"></a> `_allreduce_allgather`。分支 `mode.name.startswith('FUSED_')；x_out is None`。几何形状 `x_out_shape` 取 `[x_in.shape[0] * handler.para_info.dp_size, *x_in.shape[1:]]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1273)

<a id="rule-a73f6bf6a943f"></a> `_b12x_gemm_fp4_runner`。数据类型 `c_cutlass_dtype` 取 `getattr(cutlass, cutlass_dtype_attr) if cutlass_dtype_attr is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5867)

<a id="rule-ea2a1635920f3"></a> `_b12x_gemm_fp4_runner.B12xFp4GemmRunner.forward`。scale factor 配置 `(kernel_a_sf, kernel_b_sf)` 取 `(a_descale, b_descale.T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5981)

<a id="rule-b724b0f8f6a9e"></a> `_batch_attention_run_reference`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/attention.py#L3422)

<a id="rule-7add2704e4953"></a> `_bf16_fp4_b_descale_layout`。步幅 `stride` 取 `(k_sf * n, 1, k_sf)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L50)

<a id="rule-b50ecff51bcbb"></a> `_bmm_mxfp8_reference`。块配置 `block` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/gemm.py#L787)

<a id="rule-7d8510b941adb"></a> `_broadcast`。坐标布局 `broadcast_layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L269)

<a id="rule-92d8c21b376d9"></a> `_broadcast`。坐标布局 `broadcast_layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L272)

<a id="rule-b9bb7c6f38a67"></a> `_broadcast`。坐标布局 `broadcast_layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L269)

<a id="rule-ac125871a57f6"></a> `_broadcast`。坐标布局 `broadcast_layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L272)

<a id="rule-4b6cac5652c3f"></a> `_broadcast`。坐标布局 `broadcast_layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L269)

<a id="rule-456ad0870b836"></a> `_broadcast`。坐标布局 `broadcast_layouts` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L272)

<a id="rule-70443f21faa78"></a> `_broadcast`。坐标布局 `rhs_broadcast_layouts` 取 `[Layout(1, 0)] * (len(new_shape) - len(old_shape))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L267)

<a id="rule-4d53bcf81ba00"></a> `_broadcast`。坐标布局 `rhs_broadcast_layouts` 取 `[Layout(1, 0)] * (len(new_shape) - len(old_shape))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L267)

<a id="rule-b6197f5c316e6"></a> `_broadcast`。坐标布局 `rhs_broadcast_layouts` 取 `[Layout(1, 0)] * (len(new_shape) - len(old_shape))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L267)

<a id="rule-0c8c3cac52f89"></a> `_broadcast`。分支 `isinstance(old_shape, int)`。几何形状 `old_shape` 取 `(old_shape,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L263)

<a id="rule-343b36bce78ec"></a> `_broadcast`。分支 `isinstance(old_shape, int)`。几何形状 `old_shape` 取 `(old_shape,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L263)

<a id="rule-875f8d90fa8c9"></a> `_broadcast`。分支 `isinstance(old_shape, int)`。几何形状 `old_shape` 取 `(old_shape,)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L263)

<a id="rule-ce29e313b5c0e"></a> `_broadcast`。分支 `isinstance(old_shape, int)`。坐标布局 `sub_layouts` 取 `[layout]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L264)

<a id="rule-d69d5e0595cd2"></a> `_broadcast`。分支 `isinstance(old_shape, int)`。坐标布局 `sub_layouts` 取 `[layout]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L264)

<a id="rule-38f1bd6d41bd3"></a> `_broadcast`。分支 `isinstance(old_shape, int)`。坐标布局 `sub_layouts` 取 `[layout]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L264)

<a id="rule-4451dca4251a3"></a> `_build_fp4_routed_moe_inputs`。分支 `非（quant_mode == 'NvFP4xNvFP4'）；非（quant_mode == 'MxFP4xMxFP8'）`。缩放项 `hidden_states_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L230)

<a id="rule-840e8e2b36dd9"></a> `_build_fp8_routed_moe_inputs`。分支 `非（quant_mode == 'DeepSeekFp8'）`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L581)

<a id="rule-6f9ececb09f75"></a> `_build_seq_len_configs`。步幅 `(bsz, stride, sparsity)` 取 `(256, 16, 0.05)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L77)

<a id="rule-3f899fdf03ebd"></a> `_build_struct_dtype`。数据类型 `dtype_list` 取 `[]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/types.py#L137)

<a id="rule-aef7ab6b2b79c"></a> `_build_tensors`。数据类型 `_quantized_state_dtypes` 取 `(torch.int8, torch.float8_e4m3fn)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L204)

<a id="rule-f1bd38fe378a0"></a> `_build_tensors`。分支 `is_quantized`。缩放项 `encode_scale` 取 `quant_max / amax.clamp(min=1e-30)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L214)

<a id="rule-c9cebc3b09196"></a> `_build_tensors`。分支 `is_quantized`。缩放项 `scaled` 取 `state0_fp32 * encode_scale.unsqueeze(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L216)

<a id="rule-5ade922f60102"></a> `_build_tensors`。分支 `is_quantized`。缩放项 `state_scale` 取 `1.0 / encode_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L215)

<a id="rule-5c2cac0146cf2"></a> `_build_tensors`。分支 `非（is_quantized）`。缩放项 `state_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L227)

<a id="rule-0466f3acc1720"></a> `_calculate_block_scale_dims`。块配置 `INDESTRUCTIBLE_128x4_BLOCK_K` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8382)

<a id="rule-c0e0e69c389b3"></a> `_calculate_block_scale_dims`。块配置 `INDESTRUCTIBLE_128x4_BLOCK_M_N` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8381)

<a id="rule-f524dd8880814"></a> `_calculate_block_scale_dims`。缩放项 `block_scale_dim_k` 取 `div_up(div_up(k, block_size), INDESTRUCTIBLE_128x4_BLOCK_K) * INDESTRUCTIBLE_128x4_BLOCK_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8393)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
