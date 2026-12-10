# PORTABLE · 输入与测试条件（21）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cb3c03ad97b8c"></a> 入口要求 `block_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L166)

<a id="rule-d8f79bec8c312"></a> 入口要求 `cu_seqlens_q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L165)

<a id="rule-e2b363dc92613"></a> 入口要求 `kcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L160)

<a id="rule-7c36b1bb778ee"></a> 入口要求 `kcache.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L172)

<a id="rule-a247d7060b458"></a> 入口要求 `kscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L163)

<a id="rule-4f1f56b96d907"></a> 入口要求 `q.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L159)

<a id="rule-1a3d29ef5c12f"></a> 入口要求 `q.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L171)

<a id="rule-992101c9275af"></a> 入口要求 `qscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L162)

<a id="rule-40dcf1da7af0d"></a> 入口要求 `seqlens_kvcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L167)

<a id="rule-26c09013a8d6f"></a> 入口要求 `vcache.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L161)

<a id="rule-585cdaf54bd09"></a> 入口要求 `vcache.scalar_type() == torch::kFloat8_e4m3fn` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L173)

<a id="rule-6bc7b0e072a56"></a> 入口要求 `vscale.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L164)

<a id="rule-d7fd5600213e4"></a> 入口要求 `y.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L198)

<a id="rule-8f299a3d879cb"></a> 入口要求 `y.get_device() == q.get_device()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L199)

<a id="rule-401cf9b2e9e8e"></a> 入口要求 `y.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L201)

<a id="rule-289d4c4f21058"></a> 入口要求 `y.scalar_type() == torch::kBFloat16` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/attention/entry.cc#L200)

<a id="rule-3460e0f838019"></a> 测试要求 `block.x <= 1024` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L174)

<a id="rule-0e9406cbac915"></a> 测试要求 `block.x <= 1024` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L174)

<a id="rule-bc0d52088e0a6"></a> 测试要求 `block.x*block.y*block.z <= 1024` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L173)

<a id="rule-dd3ae2ebfcb7a"></a> 测试要求 `block.x*block.y*block.z <= 1024` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L173)

<a id="rule-fc1fcb32a15a8"></a> 测试要求 `block.y <= 1024` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L175)

<a id="rule-78e77b4211f52"></a> 测试要求 `block.y <= 1024` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L175)

<a id="rule-3ac2118370a1b"></a> 测试要求 `block.z <= 64` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L176)

<a id="rule-d9bdc3b0cddb8"></a> 测试要求 `block.z <= 64` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L176)

<a id="rule-8a0b761d5cd11"></a> 测试要求 `tiled_size.k()` 等于 `problem_size.k()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L167)

<a id="rule-78266c2f6f720"></a> 测试要求 `tiled_size.k()` 等于 `problem_size.k()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L167)

<a id="rule-532c0b6c70047"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L191)

<a id="rule-a1b7c91d8bfea"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L194)

<a id="rule-13183ea937e22"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L197)

<a id="rule-bf18c04ad6f5d"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L191)

<a id="rule-21287a95bd5ac"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L194)

<a id="rule-a8d01e985be9b"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L197)

<a id="rule-9d6c8417fd005"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L255)

<a id="rule-00ecaf9279de1"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L265)

<a id="rule-3623689a66116"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L255)

<a id="rule-ea850bf9f596f"></a> 测试要求 `result` 等于 `cudaSuccess`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L265)

<a id="rule-d3710b2cb2303"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L315)

<a id="rule-bba627402a9e7"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L315)

<a id="rule-9e7e004f2a4b2"></a> 测试要求 `block.x*block.y <= MAX_THREADS_PER_BLOCK` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L203)

<a id="rule-3aa78ea36d070"></a> 测试要求 `block.x*block.y <= MAX_THREADS_PER_BLOCK` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L203)

<a id="rule-6ffbb9a26f98d"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L240)

<a id="rule-49a66831e43aa"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L240)

<a id="rule-9488056c58494"></a> 测试要求 `problem_size.n() % THREAD_N == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L202)

<a id="rule-6ece0b304f31b"></a> 测试要求 `problem_size.n() % THREAD_N == 0` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L202)

<a id="rule-76a23a4b8b6c5"></a> 测试要求 `z_c.x` 等于 `z_c_expected.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L372)

<a id="rule-fbe61629619d3"></a> 测试要求 `z_c.x` 等于 `z_c_expected.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L371)

<a id="rule-571aad041cb46"></a> 测试要求 `z_c.x` 等于 `z_c_expected.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L372)

<a id="rule-2260490c827e4"></a> 测试要求 `z_c2.x` 等于 `z_c_expected.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L389)

<a id="rule-a2816e7e41fc7"></a> 测试要求 `z_c2.x` 等于 `z_c_expected.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L388)

<a id="rule-9162166ced748"></a> 测试要求 `z_c2.x` 等于 `z_c_expected.x`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L389)

<a id="rule-b4e7df48e3452"></a> 测试要求 `z_c2.y` 等于 `z_c_expected.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L390)

<a id="rule-a5624eaadaeb7"></a> 测试要求 `z_c2.y` 等于 `z_c_expected.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L389)

<a id="rule-626b87a12958f"></a> 测试要求 `z_c2.y` 等于 `z_c_expected.y`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L390)

<a id="rule-b3e35bd370922"></a> 入口要求 `topk_ids.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L24)

<a id="rule-021989add22c9"></a> 入口要求 `topk_ids.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L26)

<a id="rule-62fbd670772e7"></a> 入口要求 `x.device().is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L23)

<a id="rule-9d2baf75a4a06"></a> 入口要求 `x.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/fuse_moe/entry.cc#L25)

<a id="rule-75e322914f4ec"></a> 入口要求 `A.dim() == 2` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L230)

<a id="rule-9f38f37f5d1ba"></a> 入口要求 `A_sf.dim() == 2` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L254)

<a id="rule-97de4b48ae0f3"></a> 入口要求 `B.dim() == 2` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L231)

<a id="rule-c22b46fbc21a6"></a> 入口要求 `B_sf.dim() == 2` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L255)

<a id="rule-e13a5313eaa91"></a> 入口要求 `k % alignment == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L241)

<a id="rule-4f394aa3f3405"></a> 入口要求 `n % alignment == 0` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L244)

<a id="rule-fbd96ea06ac07"></a> `::downcast`。测试失败的条件是该谓词不成立：`has_int1<Stride>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L1641)

<a id="rule-6245d9d904971"></a> `::downcast`。测试失败的条件是该谓词不成立：`has_int1<Stride>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1862)

<a id="rule-f3e2deb68b1e7"></a> `::downcast`。测试失败的条件是该谓词不成立：`has_int1<Stride>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L1808)

<a id="rule-db34075d62336"></a> `::downcast`。测试失败的条件是该谓词不成立：`has_int1<Stride>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L1862)

<a id="rule-7267938044c5a"></a> 入口要求 `dz.dtype() == otype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L310)

<a id="rule-822de8cc643e5"></a> 入口要求 `dz.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L315)

<a id="rule-0a88404cdfd95"></a> 入口要求 `gamma.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L318)

<a id="rule-0ec3e4746f994"></a> 入口要求 `gamma.numel() == cols` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L397)

<a id="rule-2b40e2f1f20b9"></a> 入口要求 `mu.dtype() == ctype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L311)

<a id="rule-f0295ec7a5976"></a> 入口要求 `mu.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L316)

<a id="rule-75680224e621c"></a> 入口要求 `rsigma.dtype() == ctype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L312)

<a id="rule-67591fa306cd2"></a> 入口要求 `rsigma.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L317)

<a id="rule-fa929c02e4258"></a> 入口要求 `x.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L314)

<a id="rule-b159f91cd3251"></a> 入口要求 `colscale.dtype() == wtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L367)

<a id="rule-ec4291fac0fb6"></a> 入口要求 `colscale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L365)

<a id="rule-e11402ba38c9f"></a> 入口要求 `colscale.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L364)

<a id="rule-797623c2daa92"></a> 入口要求 `colscale.sizes() == c10::IntArrayRef{cols}` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L366)

<a id="rule-3fd3c15ec6897"></a> 入口要求 `x0.dtype() == itype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L374)

<a id="rule-b378d2433db20"></a> 入口要求 `x0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L371)

<a id="rule-ec950f7137068"></a> 入口要求 `dmask.dtype() == mtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L348)

<a id="rule-96253e9c7f0c5"></a> 入口要求 `dmask.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L349)

<a id="rule-762c40c209990"></a> 入口要求 `dx.dtype() == rtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L340)

<a id="rule-7d5bd4305a7be"></a> 入口要求 `dx.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L341)

<a id="rule-29b5e89d6a405"></a> 入口要求 `rowscale.dtype() == itype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L359)

<a id="rule-21b83fbc253ed"></a> 入口要求 `rowscale.is_contiguous()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L357)

<a id="rule-830eb80b11da0"></a> 入口要求 `rowscale.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L356)

<a id="rule-6720f36f16903"></a> 入口要求 `rowscale.sizes() == c10::IntArrayRef{rows}` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L358)

<a id="rule-f0fecf8cd1873"></a> 入口要求 `x0_subset.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L382)

<a id="rule-18f2facfa8227"></a> 入口要求 `x0_subset.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L379)

<a id="rule-10f20077f4f5f"></a> 入口要求 `z_subset.dtype() == torch::kInt32` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L389)

<a id="rule-b5ff164986290"></a> 入口要求 `z_subset.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L386)

<a id="rule-27e3b344d9292"></a> 入口要求 `gamma.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L131)

<a id="rule-ec8a9b613ddd4"></a> 入口要求 `x0.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L130)

<a id="rule-5dfb06698f7bd"></a> 入口要求 `beta.dtype() == wtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L149)

<a id="rule-1e261a0548ac7"></a> 入口要求 `beta.is_cuda()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L150)

<a id="rule-9f6e717877317"></a> 入口要求 `beta.sizes() == gamma.sizes()` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L152)

<a id="rule-ac2c114df3372"></a> 入口要求 `colscale.dtype() == wtype` 为真，不满足时走原检查的拒绝路径。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_api.cpp#L175)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
