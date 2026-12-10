# PORTABLE · 内核配置如何取值（41）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-97e639fbc13b1"></a> `BlockMergeSortStrategy::Sort`。线程布局 `thread_idx_in_thread_group_being_merged` 取 `mask & linear_tid`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_merge_sort.cuh#L453)

<a id="rule-6333062807add"></a> `BlockMergeSortStrategy::Sort`。线程数 `merged_threads_number` 取 `target_merged_threads_number / 2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_merge_sort.cuh#L431)

<a id="rule-97f3008bd08a9"></a> `BlockPermuteStoreBench.kernel`。warp 配置 `warp` 取 `tidx >> 5`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1074)

<a id="rule-b7855a890cda4"></a> `BlockPermuteStoreBench.kernel`。线程数 `mOut[bidx * BLOCK_PERM_THREADS + tidx]` 取 `acc0 + acc1 + acc2 + acc3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1137)

<a id="rule-ce392a56ae3db"></a> `BlockPermuteStoreBench.kernel`。分支 `const_expr(self.cache_mode == 'streaming')`。tile 配置 `tile` 取 `(it.to(Int64) * num_blocks_i64 + bidx.to(Int64)) % tile_count`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1086)

<a id="rule-338e9ad673dfd"></a> `BlockPermuteStoreBench.kernel`。分支 `该源位置选中的条件分支`。warp 配置 `unit_in_warp` 取 `lane >> 3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1113)

<a id="rule-d501da6abc636"></a> `BlockPermuteStoreBench.kernel`。分支 `非（const_expr(self.cache_mode == 'streaming')）`。tile 配置 `tile` 取 `bidx.to(Int64) % tile_count`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1088)

<a id="rule-e326805b08c3e"></a> `BlockRadixRank`。warp 数 `WARPS` 取 `(BLOCK_THREADS + WARP_THREADS - 1) / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L244)

<a id="rule-11b085527066a"></a> `BlockRadixRank`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L238)

<a id="rule-553a104c9c8a8"></a> `BlockRadixRank`。线程数 `LOG_WARP_THREADS` 取 `detail::log2_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L242)

<a id="rule-2e9e202807fbd"></a> `BlockRadixRank`。线程数 `WARP_THREADS` 取 `1 << LOG_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L243)

<a id="rule-0adc7ade91e27"></a> `BlockRadixRankMatch`。warp 数 `PADDED_WARPS` 取 `((WARPS & 0x1) == 0) ? WARPS + 1 : WARPS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L578)

<a id="rule-0aaa869d4e3bc"></a> `BlockRadixRankMatch`。warp 数 `WARPS` 取 `(BLOCK_THREADS + WARP_THREADS - 1) / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L576)

<a id="rule-a3ce367f5dec4"></a> `BlockRadixRankMatch`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L569)

<a id="rule-61854e3794066"></a> `BlockRadixRankMatch`。线程数 `LOG_WARP_THREADS` 取 `detail::log2_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L573)

<a id="rule-3b72676fe1e5e"></a> `BlockRadixRankMatch`。线程数 `PARTIAL_WARP_THREADS` 取 `BLOCK_THREADS % WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L575)

<a id="rule-3f21b7d391a93"></a> `BlockRadixRankMatch`。线程数 `WARP_THREADS` 取 `1 << LOG_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L574)

<a id="rule-dc71f0a820655"></a> `BlockRadixRankMatch::CallBack`。tile 配置 `TILE_ITEMS` 取 `KEYS_PER_THREAD * BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L659)

<a id="rule-31f8b1452fa67"></a> `BlockRadixRankMatchEarlyCounts`。warp 数 `BLOCK_WARPS` 取 `BLOCK_THREADS / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L901)

<a id="rule-bcc576d49be89"></a> `BlockRadixRankMatchEarlyCounts`。warp 配置 `PARTIAL_WARP_ID` 取 `BLOCK_WARPS - 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L902)

<a id="rule-b91ff377ab4d0"></a> `BlockRadixRankMatchEarlyCounts`。warp 配置 `WARP_MASK` 取 `~0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L903)

<a id="rule-61005a8e4c79c"></a> `BlockRadixRankMatchEarlyCounts`。线程布局 `BINS_PER_THREAD` 取 `(RADIX_DIGITS + BLOCK_THREADS - 1) / BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L896)

<a id="rule-68334862136e2"></a> `BlockRadixRankMatchEarlyCounts`。线程布局 `BINS_TRACKED_PER_THREAD` 取 `BINS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L897)

<a id="rule-a145c7df69065"></a> `BlockRadixRankMatchEarlyCounts`。线程数 `BLOCK_THREADS` 取 `BlockDimX`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L894)

<a id="rule-94bf1e945995b"></a> `BlockRadixRankMatchEarlyCounts`。线程数 `PARTIAL_WARP_THREADS` 取 `BLOCK_THREADS % WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L900)

<a id="rule-8e8069196f5c2"></a> `BlockRadixRankMatchEarlyCounts`。线程数 `WARP_THREADS` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L899)

<a id="rule-2d7abb5e40ac1"></a> `BlockRadixRankMatchEarlyCounts::ComputeHistogramsWarp`。分支 `条件分支 (NUM_PARTS > 1)`。线程布局 `WARP_BINS_PER_THREAD` 取 `RADIX_DIGITS / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_rank.cuh#L990)

<a id="rule-b7bc88b829b38"></a> `BlockRadixSort`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_sort.cuh#L239)

<a id="rule-060c8fd030f78"></a> `BlockReduce`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_reduce.cuh#L276)

<a id="rule-c87ca436869be"></a> `BlockReduceRaking::namespace`。warp 配置 `WARP_SYNCHRONOUS_UNGUARDED` 取 `::cuda::is_power_of_two(RAKING_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L83)

<a id="rule-071074185add2"></a> `BlockReduceRaking::namespace`。warp 配置 `WARP_SYNCHRONOUS` 取 `(RAKING_THREADS == BLOCK_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L79)

<a id="rule-2c6065f03e7f2"></a> `BlockReduceRaking::namespace`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L63)

<a id="rule-a12c6127159a8"></a> `BlockReduceRaking::namespace`。线程数 `RAKING_THREADS` 取 `BlockRakingLayout::RAKING_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L73)

<a id="rule-4be63337ef620"></a> `BlockReduceRakingCommutativeOnly::namespace`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking_commutative_only.cuh#L54)

<a id="rule-d511e7ac5782f"></a> `BlockReduceRakingCommutativeOnly::namespace`。线程数 `RAKING_THREADS` 取 `WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking_commutative_only.cuh#L68)

<a id="rule-deff0e3747d52"></a> `BlockReduceRakingCommutativeOnly::namespace`。线程数 `SHARING_THREADS` 取 `::cuda::std::max(1, BLOCK_THREADS - RAKING_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking_commutative_only.cuh#L71)

<a id="rule-52df60fe69083"></a> `BlockReduceRakingCommutativeOnly::namespace`。线程数 `WARP_THREADS` 取 `warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking_commutative_only.cuh#L62)

<a id="rule-da2315de0f2c7"></a> `BlockReduceWarpReductions::Reduce`。warp 配置 `warp_offset` 取 `warp_id * logical_warp_size`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L234)

<a id="rule-2f7d05c52cd87"></a> `BlockReduceWarpReductions::Sum`。warp 配置 `warp_offset` 取 `(warp_id * logical_warp_size)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L190)

<a id="rule-4ff6577126b9d"></a> `BlockReduceWarpReductions::namespace`。warp 大小 `logical_warp_size` 取 `::cuda::std::min(block_threads, warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L64)

<a id="rule-9daa84231ece9"></a> `BlockReduceWarpReductions::namespace`。warp 数 `warps` 取 `::cuda::ceil_div(block_threads, warp_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L61)

<a id="rule-0b7130b9e0b75"></a> `BlockReduceWarpReductions::namespace`。warp 配置 `even_warp_multiple` 取 `(block_threads % logical_warp_size == 0)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L67)

<a id="rule-a4e7db6d74dc6"></a> `BlockReduceWarpReductions::namespace`。线程数 `block_threads` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L58)

<a id="rule-5d3369f76e990"></a> `BlockRunLengthDecode`。块配置 `BLOCK_RUNS` 取 `BLOCK_THREADS * RunsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_run_length_decode.cuh#L143)

<a id="rule-0ed7dbf56138f"></a> `BlockRunLengthDecode`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_run_length_decode.cuh#L140)

<a id="rule-99c8aae840ec1"></a> `BlockScaleColHelper`。屏障 `entry_barrier_arbitrary` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1704)

<a id="rule-38ff76be5a5d1"></a> `BlockScaleColHelper`。屏障 `entry_barrier_arbitrary` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1681)

<a id="rule-22510ef0f0529"></a> `BlockScaleHelperBase`。块配置 `BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1490)

<a id="rule-a5ded15a53c7d"></a> `BlockScaleHelperBase`。块配置 `BLOCK_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1540)

<a id="rule-166d58ec607ed"></a> `BlockScaleHelperBase`。线程数 `THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1489)

<a id="rule-ce7998b4ca169"></a> `BlockScaleHelperBase`。线程数 `THREADS_PER_WARP` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm/ln_silu_headers.cuh#L1539)

<a id="rule-eb585134b6636"></a> `BlockScaledGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/block_scaled_gemm_operation_3x.hpp#L77)

<a id="rule-cf509db693dcf"></a> `BlockScaledGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/block_scaled_gemm_operation_3x.hpp#L77)

<a id="rule-bf321c0bea19d"></a> `BlockScaledGemmUniversal3xOperationBase`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L79)

<a id="rule-56fe5675275ea"></a> `BlockScaledGemmUniversal3xOperationBase`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L79)

<a id="rule-6086d6622101d"></a> `BlockScaledMoeGroupedGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L1233)

<a id="rule-83cfd18df1b73"></a> `BlockScaledMoeGroupedGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L1233)

<a id="rule-e8490b43895b3"></a> `BlockScaledMoeGroupedGemmUniversal3xOperation`。缩放项 `epilogue_scalefactor_generation` 取 `not cute::is_same_v<typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L1233)

<a id="rule-5c79aa0053ad1"></a> `BlockScan`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_scan.cuh#L214)

<a id="rule-6ac6de6a41eaa"></a> `BlockScanRaking::namespace`。warp 配置 `WARP_SYNCHRONOUS` 取 `(BLOCK_THREADS == RAKING_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_raking.cuh#L74)

<a id="rule-1ea0d63ab3787"></a> `BlockScanRaking::namespace`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_raking.cuh#L61)

<a id="rule-78400d3cf0f73"></a> `BlockScanRaking::namespace`。线程数 `RAKING_THREADS` 取 `BlockRakingLayout::RAKING_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_raking.cuh#L68)

<a id="rule-2432a27f383d2"></a> `BlockScanWarpScans::namespace`。warp 数 `WARPS` 取 `::cuda::ceil_div(BLOCK_THREADS, WARP_THREADS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_warp_scans.cuh#L60)

<a id="rule-186ba58552f5c"></a> `BlockScanWarpScans::namespace`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_warp_scans.cuh#L57)

<a id="rule-153b04d388066"></a> `BlockScanWarpScans::namespace`。线程数 `WARP_THREADS` 取 `warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_warp_scans.cuh#L54)

<a id="rule-d2435caa3f11a"></a> `BlockShuffle`。warp 数 `WARPS` 取 `(BLOCK_THREADS + WARP_THREADS - 1) / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_shuffle.cuh#L60)

<a id="rule-8c0f16b2a37d7"></a> `BlockShuffle`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_shuffle.cuh#L56)

<a id="rule-ebefcfb4ec2ac"></a> `BlockShuffle`。线程数 `LOG_WARP_THREADS` 取 `detail::log2_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_shuffle.cuh#L58)

<a id="rule-54166b3d6d66c"></a> `BlockShuffle`。线程数 `WARP_THREADS` 取 `1 << LOG_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_shuffle.cuh#L59)

<a id="rule-2fc28d45e8853"></a> `BlockSparseAttentionWrapper.plan`。块配置 `num_blocks_row` 取 `len(indptr) - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sparse.py#L303)

<a id="rule-03545c32829a8"></a> `BlockSparseAttentionWrapper.run`。分支 `rope_scale is None`。缩放项 `rope_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sparse.py#L559)

<a id="rule-ad35e2a4a801e"></a> `BlockSparseAttentionWrapper.run`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(q.size(-1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/sparse.py#L557)

<a id="rule-22b6d79239b04"></a> `BlockStore`。线程数 `BLOCK_THREADS` 取 `BlockDimX * BlockDimY * BlockDimZ`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_store.cuh#L676)

<a id="rule-9a36c2edb2f67"></a> `Buffer.ht_dispatch`。缩放项 `(x, x_scales)` 取 `x if isinstance(x, tuple) else (x, None)`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/nixl_ep/buffer.py#L570)

<a id="rule-2bd787d517c34"></a> `CUDAGraphMoE.__init__`。流配置 `self.stream` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L106)

<a id="rule-03e1fa0ac5095"></a> `CUDAGraphMoE.cleanup`。分支 `self.stream is not None`。流配置 `self.stream` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L193)

<a id="rule-4add8815e8def"></a> `CalculateSmemUsage`。分支 `非（operation.operation_kind == OperationKind.Gemm and operation.gemm_kind == GemmKind.Sparse）`。共享内存配置 `smem_per_stage` 取 `data_type_size_a * cta_shape[0] * cta_shape[2] // 8 + data_type_size_b * cta_shape[1] * cta_shape[2] // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/cutlass_library.py#L1437)

<a id="rule-902c33a605ee1"></a> `CalculateSmemUsage`。分支 `非（operation.operation_kind == OperationKind.Gemm and operation.gemm_kind == GemmKind.Sparse）`。共享内存配置 `smem_per_stage` 取 `data_type_size_a * cta_shape[0] * cta_shape[2] // 8 + data_type_size_b * cta_shape[1] * cta_shape[2] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/library.py#L1251)

<a id="rule-5041271c583a3"></a> `CalculateSmemUsage`。分支 `非（operation.operation_kind == OperationKind.Gemm and operation.gemm_kind == GemmKind.Sparse）`。共享内存配置 `smem_per_stage` 取 `data_type_size_a * cta_shape[0] * cta_shape[2] // 8 + data_type_size_b * cta_shape[1] * cta_shape[2] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/library.py#L1508)

<a id="rule-019a70a253642"></a> `CalculateSmemUsage`。分支 `非（operation.operation_kind == OperationKind.Gemm and operation.gemm_kind == GemmKind.Sparse）`。共享内存配置 `smem_per_stage` 取 `data_type_size_a * cta_shape[0] * cta_shape[2] // 8 + data_type_size_b * cta_shape[1] * cta_shape[2] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/library.py#L1593)

<a id="rule-37465101339e0"></a> `CalculateSmemUsage`。分支 `非（operation.operation_kind == OperationKind.Gemm and operation.gemm_kind == GemmKind.Sparse）`。共享内存配置 `smem_per_stage` 取 `data_type_size_a * cta_shape[0] * cta_shape[2] // 8 + data_type_size_b * cta_shape[1] * cta_shape[2] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/library.py#L1593)

<a id="rule-67f31ec55bac2"></a> `CalculateSmemUsage`。分支 `非（operation.operation_kind == OperationKind.Gemm and operation.gemm_kind == GemmKind.Sparse）`。共享内存配置 `smem_per_stage` 取 `data_type_size_a * cta_shape[0] * cta_shape[2] // 8 + data_type_size_b * cta_shape[1] * cta_shape[2] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/library.py#L1617)

<a id="rule-4f41e7f4889d7"></a> `CalculateSmemUsagePerStage`。分支 `operation.operation_kind == OperationKind.Gemm`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/library.py#L426)

<a id="rule-94ee411603198"></a> `CalculateSmemUsagePerStage`。分支 `operation.operation_kind == OperationKind.Gemm`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/library.py#L447)

<a id="rule-1f3c07ed61397"></a> `CalculateSmemUsagePerStage`。分支 `operation.operation_kind == OperationKind.Gemm`。屏障 `stage_barrier_bytes` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/library.py#L447)

<a id="rule-add7d88df5f2c"></a> `ChannelConfig`。分支 `编译分支 TEST_LAUNCH == 0`。数量 `num_samples` 取 `1000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L669)

<a id="rule-05618092eb9bd"></a> `ChannelConfig`。分支 `编译分支 TEST_LAUNCH == 0`。数量 `num_samples` 取 `1000`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L721)

<a id="rule-c2015442c75cd"></a> `CheckpointingSsuStorage`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `next_multiple_of<MMA_prop::K_SMALL>(MAX_WINDOW)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L97)

<a id="rule-fa744a3899325"></a> `CheckpointingSsuStorage`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `next_multiple_of<MMA_prop::M>(NPREDICTED)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L87)

<a id="rule-d96ed0f0c02c0"></a> `CheckpointingSsuStorage`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_N` 取 `next_multiple_of<MMA_prop::N>(NPREDICTED)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L91)

<a id="rule-3a0ecce70660f"></a> `CheckpointingSsuStorage`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemSwizzle<input_t>::ATOM_COLS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu.cuh#L118)

<a id="rule-7d29c4a7165b6"></a> `CheckpointingSsuStorage8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `MAX_WINDOW_PAD_MMA_K` 取 `next_multiple_of<MMA_prop::K_SMALL>(MAX_WINDOW)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L54)

<a id="rule-ded8f5ca9d3a4"></a> `CheckpointingSsuStorage8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_M` 取 `next_multiple_of<MMA_prop::M>(NPREDICTED)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L52)

<a id="rule-fc4b24ea0c176"></a> `CheckpointingSsuStorage8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。MMA 组织 `NPREDICTED_PAD_MMA_N` 取 `next_multiple_of<MMA_prop::N>(NPREDICTED)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L53)

<a id="rule-e4bf1f2adea2e"></a> `CheckpointingSsuStorage8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。步幅 `CB_ROW_STRIDE` 取 `SmemSwizzle<input_t>::ATOM_COLS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L57)

<a id="rule-5e63e33c2e7dc"></a> `CheckpointingSsuStorage8bit`。分支 `编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_8BIT_CUH_`。步幅 `OUTPUT_TRANSPOSE_ROW_STRIDE` 取 `D_PER_CTA + 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_8bit.cuh#L100)

<a id="rule-d3977dde25114"></a> `ChunkDeltaRuleMerge.__init__`。tile 配置 `self.num_v_tiles` 取 `V // BV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L139)

<a id="rule-f588c60a765b2"></a> `ChunkDeltaRuleMerge.kernel`。warp 配置 `warp_id` 取 `tidx // 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L324)

<a id="rule-715ac37a62451"></a> `ChunkDeltaRulePreScanFused.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L104)

<a id="rule-50c599029fe31"></a> `ChunkDeltaRulePreScanFused.__init__`。tile 配置 `self.kv_mma_tiler` 取 `(self.BV, self.BK, self.BT)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L96)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
