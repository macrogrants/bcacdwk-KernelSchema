# PORTABLE · 内核配置如何取值（93）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2dc8e0374952e"></a> `TestMnnvlMemory.test_moe_alltoall_multi_rank_single_gpu`。数据类型 `(input_entry_per_rank, vector_dim, dtype)` 取 `(128, 256, torch.float16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mnnvl_memory.py#L133)

<a id="rule-6f57ed4a4c4d6"></a> `TestParam.id`。数据类型 `dtype_name` 取 `'bf16' if self.dtype == torch.bfloat16 else 'fp8'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L82)

<a id="rule-e6dead7653305"></a> `TestSelectiveStateUpdateMTPNonContiguous.make_inputs`。步幅 `noncontiguous_batch_stride` 取 `2 * nheads * dim * dstate`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L569)

<a id="rule-181745ef0dca6"></a> `TestSelectiveStateUpdateNonContiguous.make_inputs`。步幅 `noncontiguous_batch_stride` 取 `2 * nheads * dim * dstate`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L354)

<a id="rule-5292f61387b6e"></a> `TestThreadSafety.test_concurrent_load_and_search`。线程数 `threads` 取 `[threading.Thread(target=do_load)] + [threading.Thread(target=do_search) for _ in range(5)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_configs.py#L942)

<a id="rule-7f07094f4d34b"></a> `TestTransferTelemetry::runTelemetryTransferTest`。线程数 `num_threads` 取 `1`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L504)

<a id="rule-f5172864a2600"></a> `Testbed`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L150)

<a id="rule-11e256911e33a"></a> `Testbed`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L150)

<a id="rule-04f0f28704627"></a> `Testbed3xEVT::verify`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1528)

<a id="rule-941d8bf9f427e"></a> `Testbed3xEVT::verify`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1536)

<a id="rule-e2e1a959c9f61"></a> `Testbed3xEVT::verify`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1528)

<a id="rule-1a291451e81f8"></a> `Testbed3xEVT::verify`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1529)

<a id="rule-59097d5b4dfc7"></a> `Testbed3xEVT::verify`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1537)

<a id="rule-8845adb71809a"></a> `Testbed3xEVT::verify`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1529)

<a id="rule-25066458b11e3"></a> `Testbed3xEVTnoSmem::verify`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1274)

<a id="rule-ca0c9f8b64a19"></a> `Testbed3xEVTnoSmem::verify`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1282)

<a id="rule-c640ad4b9c2d3"></a> `Testbed3xEVTnoSmem::verify`。块配置 `kBlockM` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1274)

<a id="rule-af11b210e1d49"></a> `Testbed3xEVTnoSmem::verify`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1275)

<a id="rule-85083e34620f2"></a> `Testbed3xEVTnoSmem::verify`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1283)

<a id="rule-44e0c8cf2de05"></a> `Testbed3xEVTnoSmem::verify`。块配置 `kBlockN` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1275)

<a id="rule-296f0d6cf6d3b"></a> `Testbed3xPlanarComplex`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L100)

<a id="rule-c0c64ff820afa"></a> `Testbed3xPlanarComplex`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L100)

<a id="rule-2a0322ba755ce"></a> `TestbedConv2dProblemSizes.initialize_conv2d_grouped_sizes`。线程布局 `threadblock_k` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_problem_sizes.py#L555)

<a id="rule-58bc65d8d66c8"></a> `TestbedConv2dProblemSizes.initialize_conv2d_grouped_sizes`。线程布局 `threadblock_k` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_problem_sizes.py#L555)

<a id="rule-f68564e81c315"></a> `TestbedConv2dProblemSizes.initialize_conv2d_grouped_sizes`。线程布局 `threadblock_k` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_problem_sizes.py#L555)

<a id="rule-0c5a33dba6c57"></a> `TestbedConv2dProblemSizes.initialize_conv2d_grouped_sizes`。线程布局 `threadblock_n` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/conv2d/conv2d_problem_sizes.py#L554)

<a id="rule-518ce021da6ba"></a> `TestbedConv2dProblemSizes.initialize_conv2d_grouped_sizes`。线程布局 `threadblock_n` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/conv2d/conv2d_problem_sizes.py#L554)

<a id="rule-24a05a6786275"></a> `TestbedConv2dProblemSizes.initialize_conv2d_grouped_sizes`。线程布局 `threadblock_n` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/conv2d/conv2d_problem_sizes.py#L554)

<a id="rule-30e6b02582b98"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2708)

<a id="rule-9399220fa9208"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2708)

<a id="rule-7fa07aa6d1293"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2708)

<a id="rule-88a0f58563677"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2195)

<a id="rule-938b1f19cd863"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1899)

<a id="rule-13bd5c54e31b9"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1823)

<a id="rule-b5e22b187afc3"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1899)

<a id="rule-659f32dece0dc"></a> `TestbedImpl`。MMA 组织 `mma_promotion_interval` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1899)

<a id="rule-a51178f33c2ac"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedAC` 取 `compressor_utility.get_tensorA_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L271)

<a id="rule-0184ff3967fd8"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedAC` 取 `compressor_utility.get_tensorA_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L271)

<a id="rule-20607fc3e4fe7"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedAC` 取 `compressor_utility.get_tensorA_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L271)

<a id="rule-331034345921f"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedAC` 取 `compressor_utility.get_tensorA_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L265)

<a id="rule-41e82d289b24d"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedE` 取 `compressor_utility.get_metadata_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L278)

<a id="rule-73f9404599b7d"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedE` 取 `compressor_utility.get_metadata_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L278)

<a id="rule-31baf399ef73a"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedE` 取 `compressor_utility.get_metadata_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L278)

<a id="rule-8dcb4a3bb4c6e"></a> `TestbedSparseGemmCompressor::initialize`。MMA 组织 `GemmMAlignedE` 取 `compressor_utility.get_metadata_m_physical()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L272)

<a id="rule-7e5abb07bb93b"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L447)

<a id="rule-5f0c9ee8d9f9f"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L459)

<a id="rule-701d2117cdafa"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L459)

<a id="rule-2b1fd029a8108"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentK` 取 `typename SparseConfig::TensorEAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L453)

<a id="rule-c0d65ad8de15e"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L446)

<a id="rule-bf05594daa13e"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L458)

<a id="rule-0065ffc1cbee5"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L458)

<a id="rule-777cfb94dc580"></a> `TestbedSparseGemmCompressor::run_auto`。对齐要求 `TensorEAlignmentM` 取 `typename SparseConfig::TensorEAlignmentM{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L452)

<a id="rule-de92a2a96a7fa"></a> `ThreadIndexing`。屏障 `TMA_BARRIER_SECTION_SIZE` 取 `1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1326)

<a id="rule-eac48c334e3be"></a> `TileDescription.num_threads`。分支 `self.warp_count is not None`。线程数 `threads` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/library.py#L331)

<a id="rule-49d12fc99111e"></a> `TileDescription.num_threads`。分支 `self.warp_count is not None`。线程数 `threads` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/library.py#L352)

<a id="rule-30e1b915108e1"></a> `TileDescription.num_threads`。分支 `self.warp_count is not None`。线程数 `threads` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/library.py#L352)

<a id="rule-e690587139fad"></a> `TileDescription.procedural_name`。流水级数 `emit_stages` 取 `0 if self.stages is None else self.stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/library.py#L344)

<a id="rule-9fd8a1f0cc33c"></a> `TileDescription.procedural_name`。流水级数 `emit_stages` 取 `0 if self.stages is None else self.stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/library.py#L365)

<a id="rule-ac0948c501e4c"></a> `TileDescription.procedural_name`。流水级数 `emit_stages` 取 `0 if self.stages is None else self.stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/library.py#L365)

<a id="rule-05dc44f12e61e"></a> `TileIteratorSimtDirect2dConv::add_pointer_offset`。线程布局 `threadgroup` 取 `thread_id / (ThreadBlockOutputShape::kC / ThreadOutputShape::kC)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L487)

<a id="rule-4e6808f18283e"></a> `TileIteratorSimtDirect2dConv::add_pointer_offset`。线程布局 `threadgroup` 取 `thread_id / (ThreadBlockOutputShape::kC / ThreadOutputShape::kC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L487)

<a id="rule-d606273a970df"></a> `TileIteratorSimtDirect2dConv::add_pointer_offset`。线程布局 `threadgroup` 取 `thread_id / (ThreadBlockOutputShape::kC / ThreadOutputShape::kC)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L487)

<a id="rule-00fdb696d889d"></a> `TllmGenFmhaKernel`。数量 `kDynamicNumTokensPerPageKernelKey` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaKernels.cuh#L81)

<a id="rule-895b067e8f682"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。tile 配置 `TMA_COL_TILE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1270)

<a id="rule-f88bc79ca5cd3"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。tile 配置 `TMA_ROW_TILE` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1269)

<a id="rule-2dbb55d914ee1"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。warp 数 `NUM_CONSUMER_WARPS` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1278)

<a id="rule-16a023d240f22"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。warp 配置 `ROWS_PER_WARP` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1275)

<a id="rule-f97c99d83c9bf"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。共享内存配置 `SMEM_STAGE_SIZE` 取 `SMEM_ROWS * SMEM_COLS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1281)

<a id="rule-69304e433174e"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。流水级数 `NUM_STAGES` 取 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1271)

<a id="rule-7782c248b4f1b"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。线程布局 `ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1277)

<a id="rule-108660a29fff5"></a> `TmaKernelTraits<__nv_fp8_e4m3>`。线程数 `THREADS_PER_ROW` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1274)

<a id="rule-e12968e75e4e7"></a> `TmaKernelTraitsTwoBytes`。tile 配置 `TMA_COL_TILE` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1191)

<a id="rule-d20d0e2d7c1b5"></a> `TmaKernelTraitsTwoBytes`。tile 配置 `TMA_ROW_TILE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1190)

<a id="rule-1db4389fe9cb1"></a> `TmaKernelTraitsTwoBytes`。warp 数 `NUM_CONSUMER_WARPS` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1199)

<a id="rule-f1af789be863a"></a> `TmaKernelTraitsTwoBytes`。warp 配置 `ROWS_PER_WARP` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1196)

<a id="rule-8c96db2c21b5c"></a> `TmaKernelTraitsTwoBytes`。共享内存配置 `SMEM_STAGE_SIZE` 取 `SMEM_ROWS * SMEM_COLS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1202)

<a id="rule-bbde452b3b32d"></a> `TmaKernelTraitsTwoBytes`。流水级数 `NUM_STAGES` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1192)

<a id="rule-8fac269cedcaa"></a> `TmaKernelTraitsTwoBytes`。线程布局 `ELTS_PER_THREAD` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1198)

<a id="rule-452444494c034"></a> `TmaKernelTraitsTwoBytes`。线程数 `THREADS_PER_ROW` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L1195)

<a id="rule-61e4fbec056ad"></a> `TraceTemplate.build_fi_trace_fn.fi_trace`。分支 `非（isinstance(descriptor, Scalar)）；descriptor.dtype_from is not None`。数据类型 `dtype` 取 `_dtype_str(ref_t.dtype) if ref_t is not None else 'unknown'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L718)

<a id="rule-4683aaac6b290"></a> `Transpose<ElementCount_, layout::PitchLinearShape<4,4> , int8_t>`。计数 `kElementCount` 取 `ElementCount_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/thread/transpose.h#L53)

<a id="rule-e230987622ec9"></a> `Transpose<ElementCount_, layout::PitchLinearShape<4,4> , int8_t>`。计数 `kElementCount` 取 `ElementCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/thread/transpose.h#L53)

<a id="rule-e1f14c77ffe3c"></a> `Transpose<ElementCount_, layout::PitchLinearShape<4,4> , int8_t>`。计数 `kElementCount` 取 `ElementCount_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/thread/transpose.h#L53)

<a id="rule-2124c0b441ac7"></a> `TrmmOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/trmm_operation.py#L129)

<a id="rule-6bb4b32e445bb"></a> `TrmmOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/trmm_operation.py#L129)

<a id="rule-fdf6addb773f8"></a> `TrtllmGenDecodeModule._paged_run`。分支 `isinstance(bmm1_scale, torch.Tensor)`。缩放项 `bmm1_scale` 取 `bmm1_scale * log2e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2287)

<a id="rule-93611ae348fe3"></a> `TrtllmGenDecodeModule._paged_run`。分支 `非（lse is not None）`。步幅 `lse_stride_heads` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2304)

<a id="rule-11204a50c36a8"></a> `TrtllmGenDecodeModule._paged_run`。分支 `非（lse is not None）`。步幅 `lse_stride_tokens` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2303)

<a id="rule-5e5079790f8ea"></a> `TrtllmGenMlaDecodeRunner.forward`。分支 `self.return_lse`。几何形状 `lse_shape` 取 `(batch_size * max_q_len, num_qo_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2331)

<a id="rule-388be96dabe64"></a> `TrtllmGenMlaDecodeRunner.forward`。分支 `非（self.return_lse）`。步幅 `lse_stride_heads` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2344)

<a id="rule-41180edc40e39"></a> `TrtllmGenMlaDecodeRunner.forward`。分支 `非（self.return_lse）`。步幅 `lse_stride_tokens` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2343)

<a id="rule-a149717408003"></a> `Tuning<core::detail::sm52, Key, Value>`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `NOMINAL_4B_ITEMS_PER_THREAD` 取 `9`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L99)

<a id="rule-e1fdef2c74929"></a> `Tuning<core::detail::sm52, T, U>::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `NOMINAL_4B_ITEMS_PER_THREAD` 取 `15`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L202)

<a id="rule-d640fd3dc5688"></a> `Tuning<core::detail::sm52, T>`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。缩放项 `SCALE_FACTOR_1B` 取 `sizeof(T)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L104)

<a id="rule-49acc4c5d26c4"></a> `Tuning<core::detail::sm52, T>`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。缩放项 `SCALE_FACTOR_4B` 取 `(sizeof(T) + 3) / 4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L102)

<a id="rule-20de0930919a6"></a> `Tuning<core::detail::sm60, T, U>::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `NOMINAL_4B_ITEMS_PER_THREAD` 取 `19`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L217)

<a id="rule-e8f110d58f58c"></a> `UIDs`。块配置 `BLOCK_TABLES_K_UID` 取 `201`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/decode.py#L42)

<a id="rule-880bb8a466591"></a> `UIDs`。块配置 `BLOCK_TABLES_K_UID` 取 `201`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L53)

<a id="rule-b476fcb78abf5"></a> `UIDs`。块配置 `BLOCK_TABLES_UID` 取 `200`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/decode.py#L41)

<a id="rule-19b791906bb36"></a> `UIDs`。块配置 `BLOCK_TABLES_UID` 取 `200`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cudnn/prefill.py#L52)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
