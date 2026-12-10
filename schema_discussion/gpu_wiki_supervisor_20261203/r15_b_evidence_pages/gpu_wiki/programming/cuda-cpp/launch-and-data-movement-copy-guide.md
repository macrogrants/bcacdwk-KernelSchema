# CUDA 的数据路径、启动配置与验收 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[具名 API 的实参](#category-6317310cf)

<a id="category-6317310cf"></a>

## 具名 API 的实参

- [cublasGemmEx](call-cublasgemmex.md)　`handle为 g_handle，transA为 CUBLAS_OP_N，transB为 CUBLAS_OP_N，M为 … ifndef NO_CUBLAS_HGEMM_BIN：handle为 handle，transA为 CUBLAS_OP_`

- [cudaDeviceSynchronize](call-cudadevicesynchronize.md)　`调用未传显式数据参数`

- [cudaFuncSetAttribute（1）](call-cudafuncsetattribute-1.md)　`调用未传显式数据参数 … kernel为 kernel_ptr，属性为 cudaFuncAttributeMaxDynamicSharedMemory`

- [cudaFuncSetAttribute（2）](call-cudafuncsetattribute-2.md)　`kernel为 kfn，属性为 cudaFuncAttributeMaxDynamicSharedMemorySize，值 … PipelineTest：kernel为 ordered_sequence_device〈Stages，属性为 Grou`

- [cudaFuncSetAttribute（3）](call-cudafuncsetattribute-3.md)　`PipelineTest：kernel为 pipeline_async_basic_device〈decltype(clus … ifndef FLASHINFER_MAMBA_LAUNCH_CHECKPOINTING_SSU_CUH_：kernel为`

- [cudaFuncSetAttribute（4）](call-cudafuncsetattribute-4.md)　`ifndef FLASHINFER_NORM_CUH_：kernel为 kernel，属性为 cudaFuncAttri … shared_shared：kernel为 coop_copy，属性为 cudaFuncAttributeMaxDyna`

- [cudaGetDeviceProperties（1）](call-cudagetdeviceproperties-1.md)　`调用未传显式数据参数 … TestbedConv2dWithAbsMax：属性结果为 &properties，device ordinal为 de`

- [cudaGetDeviceProperties（2）](call-cudagetdeviceproperties-2.md)　`TestbedConv2dWithBroadcast：属性结果为 &properties，device ordinal为  … ncclXmlNode：属性结果为 &devProp，device ordinal为 dev`

- [cudaLaunchCooperativeKernel](call-cudalaunchcooperativekernel.md)　`kernel为 (void *)kernel，grid为 grid，block为 block，参数为 (void ) … inner_t：kernel为 (void*) reserved::unit_test_thread_hierarchy_s`

- [cudaLaunchKernelEx（1）](call-cudalaunchkernelex-1.md)　`launch 配置为 &attn_config，kernel为 kernel，参数起点为 tma_q，tma_k， … LamportBufferLayout：launch 配置为 \ &rnConfig，kernel为 &rmsNormL`

- [cudaLaunchKernelEx（2）](call-cudalaunchkernelex-2.md)　`MultistageLaunchPolicy：launch 配置为 &cfg，kernel为 kernel，参数起点为 … neg_zero：launch 配置为 &kernelConfig，kernel为 rms_pre_post_norm_`

- [cudaMemcpy（1）](call-cudamemcpy-1.md)　`调用未传显式数据参数 … 目标为 recv_topk_idx_host，源为 output2_data，字节为 num_recv_tokens *`

- [cudaMemcpy（2）](call-cudamemcpy-2.md)　`目标为 recv_topk_weights_host，源为 output1_data，字节为 num_recv_toke … ValidationResult：目标为 topk_weights_host，源为 tw_data_ll，字节为 n`

- [cudaMemcpy（3）](call-cudamemcpy-3.md)　`XQAKernelFullHasher：目标为 &ret，源为 pVar，字节为 size，方向为 cudaMe … ncclEpGroup：目标为 &win_host，源为 ep_group-〉nccl_wins，字节为 sizeo`

- [cudaMemcpy（4）](call-cudamemcpy-4.md)　`ncclEpGroup：目标为 ep_group-〉gin_config.d_dcomms，源为 ep_group-〉g … testHndlIterator：目标为 ptr，源为 addr，字节为 len，方向为 cudaMemcpyD`

- [cudaMemcpyAsync（1）](call-cudamemcpyasync-1.md)　`目标为 &h_result，源为 d_result，字节为 sizeof(int)，方向为 cudaMemcpyDe … ncclSegmentWindow：目标为 win-〉vidmem，源为 winHost，字节为 sizeof(st`

- [cudaMemcpyAsync（2）](call-cudamemcpyasync-2.md)　`ncclSegmentWindow：目标为 winDev，源为 winDevHost，字节为 sizeof(stru … vector：目标为 dthis.data_handle()，源为 da.data_handle()，字节为 bs`

- [cudaMemset（1）](call-cudamemset-1.md)　`目标为 (void *)data_address，字节值为 0，字节数为 aligned_size … ifndef NIXL_TEST_GTEST_PLUGINS_MEMORY_HANDLER_H & ifdef HAVE_CUD`

- [cudaMemset（2）](call-cudamemset-2.md)　`ncclChannel：目标为 *ucptr，字节值为 0，字节数为 ucsize … testHndlIterator：目标为 addr，字节值为 byte，字节数为 len`

- [cudaMemsetAsync（1）](call-cudamemsetasync-1.md)　`调用未传显式数据参数 … if !defined(__CUDACC_RTC__) & alternate(if defined(CUTLASS_ENABL`

- [cudaMemsetAsync（2）](call-cudamemsetasync-2.md)　`if DG_FP8_COMPATIBLE and DG_TENSORMAP_COMPATIBLE：目标为 workspace … scalar：目标为 sX.data_handle()，字节值为 42，字节数为 sX.size() * sizeo`

- [cudaOccupancyMaxActiveBlocksPerMultiprocessor](call-cudaoccupancymaxactiveblockspermultiprocessor.md)　`调用未传显式数据参数 … stream_registry_factory_t：输出块数/SM为 &sm_occupancy，kernel为 ker`

- [cudaStreamSynchronize（1）](call-cudastreamsynchronize-1.md)　`流为 0 … scalar_sum_t：流为 s`

- [cudaStreamSynchronize（2）](call-cudastreamsynchronize-2.md)　`scalar_sum_t：流为 stream … with_get_stream_method：流为 stream.get()`

- [__shfl_down_sync](call-shfl-down-sync.md)　`mask为 0xffffffff，本 lane 的值为 sum，delta 或异或掩码为 off … traits_vec_t：mask为 0xFFFFFFFF，本 lane 的值为 x，delta 或异或掩码为 io`

- [__shfl_up_sync](call-shfl-up-sync.md)　`mask为 0xffffffff，本 lane 的值为 inc1，delta 或异或掩码为 j … ifdef DG_IN_CUDA_COMPILATION：mask为 0xffffffff，本 lane 的值为 val`

- [__shfl_xor_sync（1）](call-shfl-xor-sync-1.md)　`mask为 0xffffffff，本 lane 的值为 best_key，delta 或异或掩码为 offset … CheckpointingSsuStorage8bit：mask为 constants::MASK_ALL_LANES，本`

- [__shfl_xor_sync（2）](call-shfl-xor-sync-2.md)　`CheckpointingSsuStorage8bit：mask为 constants::MASK_ALL_LANES，本 … SoftmaxFused：mask为 int32_t(-1)，本 lane 的值为 chunk_max，delta 或`

- [__shfl_xor_sync（3）](call-shfl-xor-sync-3.md)　`SoftmaxFused：mask为 int32_t(-1)，本 lane 的值为 local_exp_max，del … traits_vec_t：mask为 0xFFFFFFFF，本 lane 的值为 x，delta 或异或掩码为 io`

- [__syncthreads](call-syncthreads.md)　`调用未传显式数据参数`

- [__syncwarp](call-syncwarp.md)　`调用未传显式数据参数 … ncclCoopTile：参与 lane 掩码为 laneMask()`

[返回CUDA 的数据路径、启动配置与验收 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)
