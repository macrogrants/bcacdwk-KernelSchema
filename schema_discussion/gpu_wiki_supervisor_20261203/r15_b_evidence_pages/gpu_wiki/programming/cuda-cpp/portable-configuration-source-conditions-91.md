# PORTABLE · 内核配置如何取值（91）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ec7ff89596803"></a> `ReshapeImpl.broadcast`。分支 `len(shape) - len(split_output_shape) > 0`。几何形状 `split_input_shape` 取 `[1] + split_input_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L154)

<a id="rule-471d1c9f3b3b1"></a> `ReshapeImpl.broadcast`。分支 `len(shape) - len(split_output_shape) > 0`。几何形状 `split_output_shape` 取 `[1] + split_output_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L152)

<a id="rule-e95622d29d7ea"></a> `ReshapeImpl.infer_merge`。几何形状 `merged_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L253)

<a id="rule-b1835fec91403"></a> `RunWorkBatch<ncclFuncSendRecv, T, RedOp, NCCL_ALGO_RING, NCCL_PROTO_SIMPLE>::run`。warp 数 `nWarps` 取 `tn/WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/sendrecv.h#L54)

<a id="rule-66cb02107848f"></a> `RunWorkBatch<ncclFuncSendRecv, T, RedOp, NCCL_ALGO_RING, NCCL_PROTO_SIMPLE>::run`。参与组或分组 `nSendWarpsForExtraGroup` 取 `NCCL_SIMPLE_EXTRA_GROUP_IF_NTHREADS_GE/WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/sendrecv.h#L128)

<a id="rule-173dbe0c649af"></a> `RunWorkColl<ncclFuncAllGather, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsBcast` 取 `NCCL_MAX_NTHREADS - nThreadsNetSend - nThreadsGather`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L253)

<a id="rule-717010757b471"></a> `RunWorkColl<ncclFuncAllGather, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsGather` 取 `work->regUsed ? roundUp(nvls->nHeads << 2, WARP_SIZE) : 8 * WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L252)

<a id="rule-fd41561c1cb1d"></a> `RunWorkColl<ncclFuncAllGather, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsNetSend` 取 `work->oneNode ? 0 : (work->netRegUsed ? WARP_SIZE : 6 * WARP_SIZE)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_gather.h#L251)

<a id="rule-c1708fbdea2a5"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIMPLE>::run`。线程数 `COLLNET_COPY_THREADS` 取 `96`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L255)

<a id="rule-0bcf1ba065fab"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsBcast` 取 `WARP_SIZE + ((hasUp && hasDn) ? COLLNET_COPY_THREADS : hasUp ? 0 : 2*COLLNET_COPY_THREADS)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L267)

<a id="rule-dbe7c9fbc67bb"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsGather` 取 `((hasUp && hasDn) ? COLLNET_COPY_THREADS : hasUp ? 2*COLLNET_COPY_THREADS : 0)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L266)

<a id="rule-e9a623ee2ae4a"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsReduce` 取 `work->nWarps*WARP_SIZE - nThreadsScatter - nThreadsGather - nThreadsBcast`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L268)

<a id="rule-8b83d7d51977d"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_COLLNET_DIRECT, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsScatter` 取 `WARP_SIZE + ((hasUp && hasDn) ? COLLNET_COPY_THREADS : hasUp ? 3*COLLNET_COPY_THREADS : 0)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L265)

<a id="rule-66c2566b4802c"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。warp 数 `bcastWarps` 取 `hasOut ? (work->regUsed ? ((totalWarps - 2) >> 1) - 1 : 2) : 0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L395)

<a id="rule-9aa14e9a9bf51"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。warp 数 `gatherWarps` 取 `work->regUsed ? 1 : (totalWarps - reduceWarps - bcastWarps) >> 1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L398)

<a id="rule-d624e747abe33"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。warp 数 `reduceWarps` 取 `work->regUsed ? (totalWarps - bcastWarps - 2) : (hasOut ? 3 : nranks <= 6 ? 7 : 5)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L396)

<a id="rule-e23c512e23513"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。warp 数 `scatterWarps` 取 `work->regUsed ? 1 : (totalWarps - reduceWarps - bcastWarps + 1) >> 1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L397)

<a id="rule-29721a15adc52"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。warp 数 `totalWarps` 取 `NCCL_MAX_NTHREADS/WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L394)

<a id="rule-bbb63d753c869"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsBcast` 取 `(bcastWarps)*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L403)

<a id="rule-c786c717abfe3"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsGather` 取 `gatherWarps*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L401)

<a id="rule-c46817e9c7e51"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsReduce` 取 `reduceWarps*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L402)

<a id="rule-225f167fb3ac9"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsScatter` 取 `scatterWarps*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L400)

<a id="rule-fa6f5856a86df"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。warp 数 `bcastWarps` 取 `hasUp ? (work->regUsed ? ((totalWarps - 2) >> 1) - 1 : 4) : 0`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L533)

<a id="rule-7a83743b7af40"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。warp 数 `gatherWarps` 取 `work->regUsed ? 1 : (totalWarps - reduceWarps - bcastWarps) >> 1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L536)

<a id="rule-02c04c5821cb1"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。warp 数 `reduceWarps` 取 `work->regUsed ? (totalWarps - bcastWarps - 2) : (hasUp ? 5 : nranks <= 6 ? 7 : 5)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L534)

<a id="rule-ce195af7dfb2d"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。warp 数 `scatterWarps` 取 `work->regUsed ? 1 : (totalWarps - reduceWarps - bcastWarps + 1) >> 1`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L535)

<a id="rule-976d5a13aa8f8"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。warp 数 `totalWarps` 取 `NCCL_MAX_NTHREADS/WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L532)

<a id="rule-3632c4bf6c0f1"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsBcast` 取 `(bcastWarps)*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L545)

<a id="rule-c85a07f014001"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsGather` 取 `gatherWarps*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L543)

<a id="rule-f19fb9b19fc70"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsReduce` 取 `reduceWarps*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L544)

<a id="rule-5f7e84ac48f65"></a> `RunWorkColl<ncclFuncAllReduce, T, RedOp, NCCL_ALGO_NVLS_TREE, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsScatter` 取 `scatterWarps*WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/all_reduce.h#L542)

<a id="rule-c11674f33f054"></a> `RunWorkColl<ncclFuncReduceScatter, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsNetRecv` 取 `work->oneNode ? 0 : (work->netRegUsed ? WARP_SIZE : 6 * WARP_SIZE)`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L221)

<a id="rule-5e7cca410583b"></a> `RunWorkColl<ncclFuncReduceScatter, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsReduce` 取 `NCCL_MAX_NTHREADS - nThreadsNetRecv - nThreadsScatter`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L223)

<a id="rule-d2e7f8f25e509"></a> `RunWorkColl<ncclFuncReduceScatter, T, RedOp, NCCL_ALGO_NVLS, NCCL_PROTO_SIMPLE>::run`。线程数 `nThreadsScatter` 取 `work->regUsed ? roundUp(nvls->nHeads << 2, WARP_SIZE) : 8 * WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/reduce_scatter.h#L222)

<a id="rule-0f19e7ec9a9c3"></a> `SM100FP8GemmRuntime.launch`。cluster 配置 `attr_val.clusterDim.y` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L895)

<a id="rule-a06e517eabe72"></a> `SM100FP8GemmRuntime.launch`。cluster 配置 `attr_val.clusterDim.z` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L896)

<a id="rule-e53dc6f0a05a7"></a> `SM100FP8GemmRuntime.launch`。块配置 `config.blockDimX` 取 `kwargs['NUM_NON_EPILOGUE_THREADS'] + kwargs['NUM_EPILOGUE_THREADS']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L907)

<a id="rule-80931da0941d8"></a> `SM100FP8GemmRuntime.launch`。块配置 `config.blockDimY` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L910)

<a id="rule-6b443a5cb2d60"></a> `SM100FP8GemmRuntime.launch`。块配置 `config.blockDimZ` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L911)

<a id="rule-6827262b94f86"></a> `SSDCombined.__init__`。几何形状 `self._fstate_shape` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L363)

<a id="rule-993b984dbbe58"></a> `SSDCombined.__init__`。数据类型 `_seq_idx_dtype_map` 取 `{torch.int32: cutlass.Int32, torch.int64: cutlass.Int64}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L327)

<a id="rule-c46ae0983c020"></a> `SSDCombined.__init__`。数据类型 `_state_dtype_map` 取 `{torch.bfloat16: cutlass.BFloat16, torch.float16: cutlass.Float16}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L313)

<a id="rule-5b2de18ed738f"></a> `SSDCombined._get_or_alloc_fstate`。几何形状 `shape` 取 `(fstate_batch, self.nheads, self.headdim, self.dstate)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L372)

<a id="rule-10f9471751013"></a> `SSDCombined.compute_seq_chunk_cumsum`。分支 `tile_state is None`。tile 配置 `tile_state` 取 `torch.empty(tile_state_bytes, dtype=torch.uint8, device=seq_idx.device) if tile_state_bytes > 0 else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_combined.py#L429)

<a id="rule-998f0aaff0ee8"></a> `SSDKernel.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L97)

<a id="rule-33e6e9ec7a77d"></a> `SSDKernel.__init__`。tile 配置 `self.epi_tile` 取 `(128, 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L98)

<a id="rule-8eb706575a749"></a> `SSDKernel.__init__`。warp 数 `self.num_regs_epilogue_warps` 取 `112`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L142)

<a id="rule-98f52cc639bb9"></a> `SSDKernel.__init__`。warp 数 `self.num_regs_pre_inter_warps` 取 `168`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L140)

<a id="rule-90785defba81e"></a> `SSDKernel.__init__`。warp 数 `self.num_regs_pre_intra_warps` 取 `208`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L141)

<a id="rule-f42f84e273209"></a> `SSDKernel.__init__`。warp 数 `self.num_regs_uniform_warps` 取 `24`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L139)

<a id="rule-1bdc8fd2f12d5"></a> `SSDKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `[12, 13, 14, 15]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L118)

<a id="rule-0d1283b286e95"></a> `SSDKernel.__init__`。warp 配置 `self.mma_inter_warp_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L112)

<a id="rule-a80e104a1ebeb"></a> `SSDKernel.__init__`。warp 配置 `self.mma_intra_warp_id` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L113)

<a id="rule-2901b5bfd9263"></a> `SSDKernel.__init__`。warp 配置 `self.pre_inter_warp_id` 取 `[4, 5, 6, 7]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L116)

<a id="rule-cb4db2487824e"></a> `SSDKernel.__init__`。warp 配置 `self.pre_intra_warp_id` 取 `[8, 9, 10, 11]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L117)

<a id="rule-e54941d99c89b"></a> `SSDKernel.__init__`。warp 配置 `self.tma_b_c_warp_id` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L114)

<a id="rule-c1e0eef93620b"></a> `SSDKernel.__init__`。warp 配置 `self.tma_deltas_x_d_states_warp_id` 取 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L115)

<a id="rule-b51c36207c1ba"></a> `SSDKernel.__init__`。几何形状 `self.tile_shape_mnk_inter1` 取 `(N, D, L)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L103)

<a id="rule-e09c182970f60"></a> `SSDKernel.__init__`。几何形状 `self.tile_shape_mnk_inter2` 取 `(L, D, N)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L104)

<a id="rule-349e128357995"></a> `SSDKernel.__init__`。几何形状 `self.tile_shape_mnk_intra1` 取 `(L, L, N)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L101)

<a id="rule-8cc5fd6aabc6c"></a> `SSDKernel.__init__`。几何形状 `self.tile_shape_mnk_intra2` 取 `(L, D, L)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L102)

<a id="rule-0fe323d6d642d"></a> `SSDKernel.__init__`。几何形状 `self.tile_shape` 取 `(L, D, N)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L83)

<a id="rule-1542121021f9d"></a> `SSDKernel._compute_grid`。分支 `cutlass.const_expr(self.has_varlen)`。块配置 `num_blocks` 取 `num_seqs * EH`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3259)

<a id="rule-14027a79003e6"></a> `SSDKernel._compute_grid`。分支 `非（cutlass.const_expr(self.has_varlen)）`。块配置 `num_blocks` 取 `B * EH`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3261)

<a id="rule-b15ffbeae0da1"></a> `SSDKernel._setup_attributes`。坐标布局 `self.d_linear_smem_layout` 取 `cute.make_layout((self.tile_shape_mnk_inter2[1], self.input_stages)) if self.d_has_hdim else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L351)

<a id="rule-7c8816843606a"></a> `SSDKernel._setup_attributes`。流水级数 `self.initial_state_load_stages` 取 `1 if self.has_init_states else 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L185)

<a id="rule-03ba17f20bee9"></a> `SSDKernel._warp_epilog`。tile 配置 `subtile_coord` 取 `(None, None, None, epi_m, epi_n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1954)

<a id="rule-00678435600d2"></a> `SSDKernel._warp_epilog`。tile 配置 `tiled_s2r_x` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1826)

<a id="rule-e00bde1a4b615"></a> `SSDKernel._warp_pre_inter`。tile 配置 `tiled_s2r_p_io` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1307)

<a id="rule-7408799711a96"></a> `SSDKernel._warp_pre_inter`。tile 配置 `tiled_s2r_p_state` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1316)

<a id="rule-2b1cfa5e8f73a"></a> `SSDKernel._warp_pre_inter`。分支 `cutlass.const_expr(self.has_varlen)；chunk_size_limit < L or chunk_offset > 0；l_coord >= chunk_size_limit or l_coord < chunk_offset`。缩放项 `tScaledB[reg_idx]` 取 `0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1512)

<a id="rule-f70649bdd3be2"></a> `SSDKernel._warp_pre_intra`。分支 `cutlass.const_expr(self.has_varlen)；chunk_size_limit < L or chunk_offset > 0；m >= chunk_size_limit or m < chunk_offset or n >= chunk_size_limit or (n < chunk_offset)`。tile 配置 `tTR_rQ[subtile_idx]` 取 `0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2362)

<a id="rule-dbfd737358d48"></a> `SSDKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_intra1.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L823)

<a id="rule-a3061eda61924"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`。线程布局 `num_elements_per_thread` 取 `128 // dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4004)

<a id="rule-56e6e38e34ffa"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`。线程数 `num_threads_per_col` 取 `self.tile_shape_mnk_inter1[0] // num_elements_per_thread`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4006)

<a id="rule-cb462d7aa00da"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`。线程数 `num_threads_per_row` 取 `128 // num_threads_per_col`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4007)

<a id="rule-1060231a3d8ac"></a> `SafeFP4`。分支 `该源位置选中的条件分支`。A 的元素对齐 `SwappedAlignmentA` 取 `SwapAB ? AlignmentWeight : AlignmentAct`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L485)

<a id="rule-ab004fe0f604d"></a> `SafeFP4`。分支 `该源位置选中的条件分支`。B 的元素对齐 `SwappedAlignmentB` 取 `SwapAB ? AlignmentAct : AlignmentWeight`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L486)

<a id="rule-6a0897db0e277"></a> `ScaledAcc`。对齐要求 `AlignmentScalar` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L92)

<a id="rule-47dfb8fb64ad8"></a> `ScaledAcc`。对齐要求 `AlignmentScalar` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L104)

<a id="rule-e4face6543d09"></a> `ScaledAcc`。对齐要求 `AlignmentScalar` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L104)

<a id="rule-6b7c83ad36b86"></a> `ScaledAcc`。对齐要求 `AlignmentScalar` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L103)

<a id="rule-b7cadc35e9520"></a> `ScaledLinCombPerColBiasEltAct`。缩放项 `IsScaleFactorSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L378)

<a id="rule-3e30c79c4ae77"></a> `ScaledLinCombPerColBiasEltAct`。缩放项 `IsScaleFactorSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L378)

<a id="rule-33a94de1eb5ba"></a> `ScaledLinCombPerColBiasEltAct`。缩放项 `IsScaleFactorSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L359)

<a id="rule-027e585f9ae26"></a> `ScaledLinCombPerColBiasEltActAmaxAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L451)

<a id="rule-2aaafb9d72aeb"></a> `ScaledLinCombPerColBiasEltActAmaxAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L451)

<a id="rule-bb2bec6dd02de"></a> `ScaledLinCombPerColBiasEltActAmaxAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L432)

<a id="rule-23b2e96f1ca1d"></a> `ScaledLinCombPerRowBiasEltAct`。缩放项 `IsScaleFactorSupported` 取 `true`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L221)

<a id="rule-342b6d714686e"></a> `ScaledLinCombPerRowBiasEltAct`。缩放项 `IsScaleFactorSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L357)

<a id="rule-bbe1aed541359"></a> `ScaledLinCombPerRowBiasEltAct`。缩放项 `IsScaleFactorSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L357)

<a id="rule-552650c468b77"></a> `ScaledLinCombPerRowBiasEltAct`。缩放项 `IsScaleFactorSupported` 取 `true`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L338)

<a id="rule-c53142780f109"></a> `ScaledLinCombPerRowBiasEltActAmaxAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L257)

<a id="rule-9dd664e0d9805"></a> `ScaledLinCombPerRowBiasEltActAmaxAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/operations.hpp#L414)

<a id="rule-8e6c8e0efc52e"></a> `ScaledLinCombPerRowBiasEltActAmaxAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/operations.hpp#L414)

<a id="rule-9e2575229fa40"></a> `ScaledLinCombPerRowBiasEltActAmaxAux`。A 的元素对齐 `AlignmentAux` 取 `AlignmentAux_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/operations.hpp#L395)

<a id="rule-52d4d68233226"></a> `ScaledSumNormalizePostprocess`。块配置 `kSupportsBlockPerToken` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L395)

<a id="rule-903dfcf71d1bd"></a> `ScanTileState<T, false>`。tile 配置 `TILE_STATUS_PADDING` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L868)

<a id="rule-08be104ebcb55"></a> `ScanTileState<T, false>`。tile 配置 `description_bytes_per_tile` 取 `sizeof(StatusWord)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L875)

<a id="rule-1af428e59af18"></a> `ScanTileState<T, false>`。tile 配置 `payload_bytes_per_tile` 取 `sizeof(Uninitialized<T>)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L876)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
