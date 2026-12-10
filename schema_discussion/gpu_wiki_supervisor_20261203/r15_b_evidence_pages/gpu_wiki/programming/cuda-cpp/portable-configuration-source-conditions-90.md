# PORTABLE · 内核配置如何取值（90）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2c7c7879c6d05"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L251)

<a id="rule-f3dff0db5e75d"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L251)

<a id="rule-2c1244d4dccb0"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L305)

<a id="rule-67745d9f542f6"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L305)

<a id="rule-a247bce6221da"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L136)

<a id="rule-5b675d2045210"></a> `PipelineTest`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L136)

<a id="rule-677511a8120a2"></a> `PipelineTest`。线程数 `ThreadsPerGroup` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L134)

<a id="rule-de7d50157637b"></a> `PipelineTest`。线程数 `ThreadsPerGroup` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/sequence_barrier.cu#L134)

<a id="rule-22f310aee0029"></a> `PipelineTest::run`。参与组或分组 `MathWarpGroupCountPersistent` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L345)

<a id="rule-08372415356d5"></a> `PipelineTest::run`。参与组或分组 `MathWarpGroupCountPersistent` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L345)

<a id="rule-afc9dfed486a7"></a> `PipelineTest::run`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L344)

<a id="rule-b961d87c53a8a"></a> `PipelineTest::run`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L344)

<a id="rule-308cf58e7254c"></a> `PolicyTraits`。线程数 `tierThreads_` 取 `tierMaxExp_ <= 1024 ? tierMaxExp_ : 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L763)

<a id="rule-875adecbf7e8a"></a> `PolicyTraits`。线程数 `tierThreads_` 取 `tierMaxExp_ <= 1024 ? tierMaxExp_ : 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L791)

<a id="rule-faa176f92f517"></a> `PolicyTraits`。线程数 `tierThreads_` 取 `tierMaxExp_ <= 1024 ? tierMaxExp_ : 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fused_moe/RoutingCustomPolicy.cuh#L910)

<a id="rule-47219d31edae8"></a> `Primitives<T, RedOp, Fan, Direct, ProtoLL128, P2p, isNetOffload>::GenericOp`。warp 数 `nwarps` 取 `nthreads/WARP_SIZE`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/prims_ll128.h#L299)

<a id="rule-993f94323f51a"></a> `PtrArrayTmaWarpSpecialized`。参与组或分组 `NumEpilogueWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/dispatch_policy.hpp#L58)

<a id="rule-4ecf7eafc8424"></a> `PtrArrayTmaWarpSpecialized`。参与组或分组 `NumEpilogueWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/dispatch_policy.hpp#L58)

<a id="rule-8c332f089bfc3"></a> `PtrArrayTmaWarpSpecialized`。参与组或分组 `NumEpilogueWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/dispatch_policy.hpp#L58)

<a id="rule-10260f2102e4c"></a> `PtrArrayTmaWarpSpecialized`。参与组或分组 `NumEpilogueWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/dispatch_policy.hpp#L58)

<a id="rule-d2f208c4891fe"></a> `PtrArrayTmaWarpSpecializedCooperative`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/dispatch_policy.hpp#L60)

<a id="rule-af6235287e677"></a> `PtrArrayTmaWarpSpecializedCooperative`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/dispatch_policy.hpp#L60)

<a id="rule-8a459cbedcaef"></a> `PtrArrayTmaWarpSpecializedCooperative`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/dispatch_policy.hpp#L60)

<a id="rule-ce99c4329fe83"></a> `PtrArrayTmaWarpSpecializedCooperative`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/dispatch_policy.hpp#L60)

<a id="rule-d6a5bdb45b04a"></a> `PtrArrayTmaWarpSpecializedPingpong`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/dispatch_policy.hpp#L59)

<a id="rule-bafc3c9fc1be7"></a> `PtrArrayTmaWarpSpecializedPingpong`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/dispatch_policy.hpp#L59)

<a id="rule-c571181fa7454"></a> `PtrArrayTmaWarpSpecializedPingpong`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/dispatch_policy.hpp#L59)

<a id="rule-f1ad4a0496b17"></a> `PtrArrayTmaWarpSpecializedPingpong`。参与组或分组 `NumEpilogueWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/dispatch_policy.hpp#L59)

<a id="rule-0485264025eb3"></a> `PtxPolicy`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。tile 配置 `ITEMS_PER_TILE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L84)

<a id="rule-0147ae9bed956"></a> `PtxPolicy`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。tile 配置 `ITEMS_PER_TILE` 取 `_BLOCK_THREADS * _ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L88)

<a id="rule-b2eb25a3840b4"></a> `PtxPolicy`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `ITEMS_PER_THREAD` 取 `_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L86)

<a id="rule-cf891298551d2"></a> `PtxPolicy`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `ITEMS_PER_THREAD` 取 `_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L83)

<a id="rule-c98eec3d87717"></a> `PtxPolicy`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程数 `BLOCK_THREADS` 取 `_BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L85)

<a id="rule-0f52a56a5e8a7"></a> `PtxPolicy`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程数 `BLOCK_THREADS` 取 `_BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L82)

<a id="rule-18c2abac6be56"></a> `PtxPolicy::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。tile 配置 `ITEMS_PER_TILE` 取 `_BLOCK_THREADS * _ITEMS_PER_THREAD - 1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L187)

<a id="rule-956341d53210d"></a> `PtxPolicy::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `ITEMS_PER_THREAD` 取 `_ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L186)

<a id="rule-9218a85907b4e"></a> `PtxPolicy::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程数 `BLOCK_THREADS` 取 `_BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L185)

<a id="rule-624e0764403f6"></a> `PyTorchExtensionTest.test_conv2d_dgrad`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L251)

<a id="rule-b24aef26ae9c1"></a> `PyTorchExtensionTest.test_conv2d_dgrad`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L251)

<a id="rule-55eb0e8a1e5aa"></a> `PyTorchExtensionTest.test_conv2d_dgrad`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L251)

<a id="rule-104bc6a8b6e79"></a> `PyTorchExtensionTest.test_conv2d_fprop`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L208)

<a id="rule-2a1ed4e761d17"></a> `PyTorchExtensionTest.test_conv2d_fprop`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L208)

<a id="rule-d8cfeab5f164b"></a> `PyTorchExtensionTest.test_conv2d_fprop`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L208)

<a id="rule-e82952b93d5de"></a> `PyTorchExtensionTest.test_conv2d_wgrad`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/emit/pytorch.py#L285)

<a id="rule-1ddb720bda642"></a> `PyTorchExtensionTest.test_conv2d_wgrad`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/emit/pytorch.py#L285)

<a id="rule-836e0ebbbbacb"></a> `PyTorchExtensionTest.test_conv2d_wgrad`。步幅 `stride` 取 `(problem_size.stride_h, problem_size.stride_w)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/emit/pytorch.py#L285)

<a id="rule-5b4af452b8e6a"></a> `QKRMSNormKernel.__call__`。tile 配置 `tiler_1d` 取 `(1, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L497)

<a id="rule-f080dd49fc4e5"></a> `QKRMSNormKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L462)

<a id="rule-b9dd781aed9ef"></a> `QKRMSNormKernel.__init__`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L454)

<a id="rule-6cadbddd350e7"></a> `QKRMSNormKernel.__init__`。分支 `self.copy_bits >= 32`。tile 配置 `tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * elem_bytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L465)

<a id="rule-f44675078105b"></a> `QKRMSNormKernel._smem_size_in_bytes`。分支 `self.use_async_copy`。tile 配置 `tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * (self.dtype.width // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L473)

<a id="rule-b3a497e4134e2"></a> `QKRMSNormKernel._smem_size_in_bytes`。分支 `非（self.use_async_copy）`。tile 配置 `tile_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L477)

<a id="rule-e3764c7554503"></a> `QKRMSNormKernel.kernel`。cluster 配置 `cluster_n` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L563)

<a id="rule-87951352cbf7d"></a> `QKRMSNormKernel.kernel`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L538)

<a id="rule-b7595c8bf0682"></a> `QuantMode`。缩放项 `FP8_BLOCK_SCALE_DEEPSEEK` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/utils.py#L34)

<a id="rule-34fce3ec22867"></a> `QuantMode`。缩放项 `FP8_BLOCK_SCALE_MXFP8` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/utils.py#L35)

<a id="rule-68341e0e59560"></a> `QuantType`。注意力头配置 `QPERTOKEN_PERHEAD_KPERTENSOR_VPERTENSOR` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/attention.py#L10)

<a id="rule-e8f92a57a01b8"></a> `RMSNormKernel.__call__`。tile 配置 `tiler_mn` 取 `(self.rows_per_block, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L221)

<a id="rule-15ff44b68ba66"></a> `RMSNormKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L97)

<a id="rule-a54774e117302"></a> `RMSNormKernel.__init__`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L89)

<a id="rule-78537cdce33b7"></a> `RMSNormKernel.__init__`。分支 `self.copy_bits >= 32`。tile 配置 `tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * elem_bytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L100)

<a id="rule-8564b7522d7fa"></a> `RMSNormKernel._estimate_smem_bytes`。tile 配置 `cols_per_tile` 取 `vec_size * num_vec_blocks * threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L140)

<a id="rule-5eaf543139ce6"></a> `RMSNormKernel._estimate_smem_bytes`。tile 配置 `tile_bytes` 取 `rows_per_block * cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L142)

<a id="rule-a877baae7dd1b"></a> `RMSNormKernel._estimate_smem_bytes`。块配置 `rows_per_block` 取 `num_threads // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L131)

<a id="rule-cdbf5fcf06a37"></a> `RMSNormKernel._make_tv_layout`。几何形状 `shape` 取 `((threads_per_row, rows_per_block), (vec_size, num_vec_blocks))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L175)

<a id="rule-83c7f7dfd3289"></a> `RMSNormKernel._make_tv_layout`。步幅 `stride` 取 `((vec_size * rows_per_block, 1), (rows_per_block, rows_per_block * vec_size * threads_per_row))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L179)

<a id="rule-9b295ea2992fa"></a> `RMSNormKernel._smem_size_in_bytes`。分支 `self.use_async_copy`。tile 配置 `tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * (self.dtype.width // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L187)

<a id="rule-b411f667264fa"></a> `RMSNormKernel._smem_size_in_bytes`。分支 `非（self.use_async_copy）`。tile 配置 `tile_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L191)

<a id="rule-46109ae8109ba"></a> `RMSNormQuantKernel.__call__`。tile 配置 `tiler_mn` 取 `(self.rows_per_block, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L774)

<a id="rule-8c544f629397a"></a> `RMSNormQuantKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L728)

<a id="rule-a8623e8eef2e6"></a> `RMSNormQuantKernel.__init__`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L720)

<a id="rule-302da918d72a2"></a> `RMSNormQuantKernel.__init__`。分支 `self.H_per_cta > 8192 and self.num_threads < 256`。线程数 `self.num_threads` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L719)

<a id="rule-674971955ddaa"></a> `RMSNormQuantKernel.__init__`。分支 `self.copy_bits >= 32`。tile 配置 `tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * elem_bytes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L731)

<a id="rule-20cf24854bb7a"></a> `RMSNormQuantKernel._smem_size_in_bytes`。分支 `self.use_async_copy`。tile 配置 `tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * (self.dtype.width // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L739)

<a id="rule-eaf2bdd9be51d"></a> `RMSNormQuantKernel._smem_size_in_bytes`。分支 `非（self.use_async_copy）`。tile 配置 `tile_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L743)

<a id="rule-ab2da25db89b8"></a> `RMSNormQuantKernel.kernel`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L959)

<a id="rule-8c50a5c63eb16"></a> `Rank2KOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/rank_2k_operation.py#L131)

<a id="rule-b02f9ec6f27f2"></a> `Rank2KOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/rank_2k_operation.py#L131)

<a id="rule-05128e44e327e"></a> `RankKOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/rank_k_operation.py#L129)

<a id="rule-764fe2ccc62b5"></a> `RankKOperation.core_name`。分支 `self.tile_description.math_instruction.opcode_class == OpcodeClass.TensorOp or self.tile_description.math_instruction.opcode_class == OpcodeClass.WmmaTensorOp`。几何形状 `inst_shape` 取 `'%d%d%d' % tuple(self.tile_description.math_instruction.instruction_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/rank_k_operation.py#L129)

<a id="rule-a914821034c5f"></a> `ReduceAgent::Plan::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。tile 配置 `ITEMS_PER_TILE` 取 `ptx_plan::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L189)

<a id="rule-31418a2a5e7d0"></a> `ReduceAgent::Plan::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `ITEMS_PER_THREAD` 取 `ptx_plan::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L187)

<a id="rule-cf23a76d1c6fd"></a> `ReduceAgent::Plan::namespace`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程数 `BLOCK_THREADS` 取 `ptx_plan::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce.h#L188)

<a id="rule-47ef450940ed5"></a> `ReduceByKeyAgent`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。tile 配置 `ITEMS_PER_TILE` 取 `ptx_plan::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L180)

<a id="rule-5e3e849983381"></a> `ReduceByKeyAgent`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程布局 `ITEMS_PER_THREAD` 取 `ptx_plan::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L179)

<a id="rule-140b5d5c91ffb"></a> `ReduceByKeyAgent`。分支 `编译分支 _CCCL_CUDA_COMPILATION()`。线程数 `BLOCK_THREADS` 取 `ptx_plan::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L178)

<a id="rule-28d50a0ebf008"></a> `ReduceByKeyScanTileState<ValueT, KeyT, true>`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。tile 配置 `TILE_STATUS_PADDING` 取 `detail::warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L1053)

<a id="rule-16dc8b7522be9"></a> `ReductionArguments.__init__`。步幅 `self.partition_stride` 取 `problem_size[0] * problem_size[1] * DataTypeSize[operation.C.element] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L110)

<a id="rule-5ab62a47fd32a"></a> `ReductionArguments.__init__`。步幅 `self.partition_stride` 取 `problem_size[0] * problem_size[1] * DataTypeSize[operation.C.element] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L113)

<a id="rule-3d23b0bab2724"></a> `ReductionArguments.__init__`。步幅 `self.partition_stride` 取 `problem_size[0] * problem_size[1] * DataTypeSize[operation.C.element] // 8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L113)

<a id="rule-14d3d4224adf7"></a> `ReductionOperation.configuration_name`。线程布局 `threadblock` 取 `'%dx%d' % (self.shape.row, self.shape.column)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L363)

<a id="rule-11c5517b3c8b8"></a> `ReductionOperation.configuration_name`。线程布局 `threadblock` 取 `'%dx%d' % (self.shape.row, self.shape.column)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L366)

<a id="rule-f7d62a3825e0a"></a> `ReductionOperation.configuration_name`。线程布局 `threadblock` 取 `'%dx%d' % (self.shape.row, self.shape.column)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L366)

<a id="rule-0b372f1319ea5"></a> `ReductionRT.plan`。几何形状 `block_shape` 取 `[self.operation.shape.column // self.elements_per_access, self.operation.shape.row, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L274)

<a id="rule-d7edcdf95a88e"></a> `ReductionRT.plan`。几何形状 `block_shape` 取 `[self.operation.shape.column // self.elements_per_access, self.operation.shape.row, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L277)

<a id="rule-189ba36463bda"></a> `ReductionRT.plan`。几何形状 `block_shape` 取 `[self.operation.shape.column // self.elements_per_access, self.operation.shape.row, 1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L277)

<a id="rule-0c4d2736ee889"></a> `RegBoundScaling`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程布局 `ITEMS_PER_THREAD` 取 `result.items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L142)

<a id="rule-fbcfa40f0e57a"></a> `RegBoundScaling`。分支 `编译分支 _CCCL_DOXYGEN_INVOKED`。线程数 `BLOCK_THREADS` 取 `result.block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_arch.cuh#L143)

<a id="rule-2b3a10e8ff556"></a> `ReshapeImpl.broadcast`。几何形状 `broadcast_split_input_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L171)

<a id="rule-6eca34a670865"></a> `ReshapeImpl.broadcast`。分支 `len(shape) - len(split_output_shape) > 0`。几何形状 `flatten_split_shape` 取 `[1] + flatten_split_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L153)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
