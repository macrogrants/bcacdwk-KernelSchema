# PORTABLE · 类型如何绑定到实现（34）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-5de1c84fea7e1b"></a> `Trmm`。`TrmmKernel` 通过 `DefaultTrmmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kTransformAKernel`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kTransformBKernel`, `kAlignmentBKernel`, `kSideMode`, `kFillMode`, `kDiagType`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L312)

<a id="body-a1168f30d6759f"></a> `Trmm`。`TrmmKernel` 通过 `DefaultTrmmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kTransformAKernel`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kTransformBKernel`, `kAlignmentBKernel`, `kSideMode`, `kFillMode`, `kDiagType`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L312)

<a id="body-fc758b587b079e"></a> `Trmm`。`TrmmKernel` 通过 `DefaultTrmmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kTransformAKernel`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kTransformBKernel`, `kAlignmentBKernel`, `kSideMode`, `kFillMode`, `kDiagType`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L312)

<a id="body-ba3a5da77248a2"></a> `Trmm`。`TrmmKernel` 通过 `DefaultTrmmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kTransformAKernel`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kTransformBKernel`, `kAlignmentBKernel`, `kSideMode`, `kFillMode`, `kDiagType`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L312)

<a id="body-b891288307f632"></a> `VSMemHelper`。`AgentBlockSortT` 在编译时由 `MergeSortHelperT` 的 `block_sort_agent_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_merge_sort.cuh#L194)

<a id="body-4a8a3ffb9ac62c"></a> `WorkspaceInfo`。`Profile` 在编译时由 `tensorrt_llm::cutlass_extensions` 的 `CutlassGemmConfig` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/flashinfer_cutlass_fused_moe_binding.cu#L810)

<a id="body-55523f04fa9824"></a> `Write`。`async` 在编译时由 `cuda::std` 的 `false_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/pair.pass.cpp#L29)

<a id="body-058268b80d54f9"></a> `Write`。`async` 在编译时由 `cuda::std` 的 `false_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/tuple.pass.cpp#L29)

<a id="body-cf6d968d554211"></a> `_2SM`。`arch` 在编译时由 `cutlass::arch` 的 `Sm100` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_cutlass_template.h#L105)

<a id="body-e17d5cab64874d"></a> `_2SM`。`arch` 在编译时由 `cutlass::arch` 的 `Sm100` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_cutlass_template.h#L97)

<a id="body-c88cb307db6e7e"></a> `__TOptionData`。运算类型 `__TOptionData` 在此特化采用 `struct { real S; real X; real MuByT; real VBySqrtT; }`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_common.cuh#L69)

<a id="body-dcdbeafb5027de"></a> `__TOptionValue`。运算类型 `__TOptionValue` 在此特化采用 `struct { real Expected; real Confidence; }`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_common.cuh#L78)

<a id="body-3d2e1a1d048bd2"></a> `allocator_type`。`allocator_type` 在编译时由 `storage_type` 的 `allocator_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L65)

<a id="body-7a77447d9aa6d9"></a> `arrive_and_wait`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/latch.pass.cpp#L35)

<a id="body-2233adc5d5c5aa"></a> `barrier_arrive`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier.pass.cpp#L67)

<a id="body-ef821001f4fa8b"></a> `barrier_arrive_and_wait`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.std.pass.cpp#L40)

<a id="body-5dbeab82e105c5"></a> `barrier_arrive_and_wait`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.cuda.pass.cpp#L40)

<a id="body-16a0ffa7973316"></a> `barrier_parity_wait`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.std.pass.cpp#L56)

<a id="body-92d820e4afec3c"></a> `barrier_parity_wait`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.cuda.pass.cpp#L56)

<a id="body-b9d8e1de10b50d"></a> `barrier_wait`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier.pass.cpp#L81)

<a id="body-bb83ceef89510d"></a> `bf16`。`bf16` 在编译时由 `cutlass` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/defines.h#L6)

<a id="body-77dcd1ebffa3fe"></a> `bidirectional_host_iterator_tag`。`bidirectional_host_iterator_tag` 在编译时由 `::cuda::std` 的 `bidirectional_iterator_tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_categories.h#L180)

<a id="body-4abf91f4cabdc6"></a> `cg`。`DTypeKV_D` 在编译时由 `DecodeParams` 的 `DTypeKV` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L232)

<a id="body-f74dc80636080b"></a> `cg`。`DTypeKV_D` 在编译时由 `DecodeParams` 的 `DTypeKV` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L208)

<a id="body-44c94e7f05f85f"></a> `cg`。`DTypeKV_P` 在编译时由 `PrefillParams` 的 `DTypeKV` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L190)

<a id="body-079bd6ea82ee2a"></a> `cg`。`DTypeKV_P` 在编译时由 `PrefillParams` 的 `DTypeKV` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L190)

<a id="body-61e87e71e46a02"></a> `cg`。`DTypeO_D` 在编译时由 `DecodeParams` 的 `DTypeO` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L233)

<a id="body-a96c9b28e045fe"></a> `cg`。`DTypeO_D` 在编译时由 `DecodeParams` 的 `DTypeO` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L209)

<a id="body-0d35a1e24813ca"></a> `cg`。`DTypeO_P` 在编译时由 `PrefillParams` 的 `DTypeO` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L191)

<a id="body-1f2a9f8626f586"></a> `cg`。`DTypeO_P` 在编译时由 `PrefillParams` 的 `DTypeO` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L191)

<a id="body-9ec8efb041b059"></a> `cg`。`DTypeQ_D` 在编译时由 `DecodeParams` 的 `DTypeQ` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L231)

<a id="body-f8883b24abffab"></a> `cg`。`DTypeQ_D` 在编译时由 `DecodeParams` 的 `DTypeQ` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L207)

<a id="body-49faa3e3b0afbd"></a> `cg`。`DTypeQ_P` 在编译时由 `PrefillParams` 的 `DTypeQ` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L189)

<a id="body-3461a2df54f78d"></a> `cg`。`DTypeQ_P` 在编译时由 `PrefillParams` 的 `DTypeQ` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L189)

<a id="body-682d0267f181fc"></a> `chrono`。`file_clock` 在编译时由 `::cuda::std::__fs::filesystem` 的 `_FilesystemClock` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__chrono/file_clock.h#L43)

<a id="body-30b7945a1df55f"></a> `compute_t`。`compute_t` 在编译时由 `Base` 的 `compute_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L115)

<a id="body-ce3c713adacb9f"></a> `const_iterator`。`const_iterator` 在编译时由 `storage_type` 的 `const_iterator` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L68)

<a id="body-eec41c05ca9419"></a> `const_pointer`。`const_pointer` 在编译时由 `storage_type` 的 `const_pointer` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L60)

<a id="body-4d4a744b225182"></a> `const_reference`。`const_reference` 在编译时由 `Array` 的 `const_reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/aligned_buffer.h#L85)

<a id="body-76db5246866f8c"></a> `const_reference`。`const_reference` 在编译时由 `Array` 的 `const_reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/aligned_buffer.h#L85)

<a id="body-a0240a5a2d5636"></a> `const_reference`。`const_reference` 在编译时由 `Array` 的 `const_reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/aligned_buffer.h#L85)

<a id="body-c7469a736b9c15"></a> `const_reference`。`const_reference` 在编译时由 `storage_type` 的 `const_reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L62)

<a id="body-99b27cc29f8667"></a> `count_down`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/latch.pass.cpp#L22)

<a id="body-5bcb161cc78320"></a> `cuda`。`_Hierarchy` 在编译时由 `_Config` 的 `hierarchy_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__launch/launch.cuh#L111)

<a id="body-464cfc06e602a9"></a> `cuda_memory_resource`。`memory_resource` 在编译时由 `detail` 的 `device_memory_resource` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/memory_resource.h#L79)

<a id="body-824f696edea027"></a> `cuda_memory_resource`。`universal_host_pinned_memory_resource` 在编译时由 `detail` 的 `pinned_memory_resource` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/memory_resource.h#L89)

<a id="body-94e70ebaae58cf"></a> `cuda_memory_resource`。`universal_memory_resource` 在编译时由 `detail` 的 `managed_memory_resource` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/memory_resource.h#L84)

<a id="body-7ab531cf042a67"></a> `cutlass_test`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L545)

<a id="body-476e19f4c92b51"></a> `cutlass_test`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L545)

<a id="body-3a426b29066a94"></a> `detail`。`device_t` 在编译时由 `thrust::system::__THRUST_DEVICE_SYSTEM_NAMESPACE::detail` 的 `par_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/execution_policy.h#L43)

<a id="body-72e4a8f25cddfc"></a> `dev_tag`。`dev_tag` 在编译时由 `thrust` 的 `device_system_tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_minimum_system.cu#L21)

<a id="body-7dbbebe7031898"></a> `device_ptr_memory_resource`。`upstream_ptr` 在编译时由 `Upstream` 的 `pointer` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/device_allocator.h#L44)

<a id="body-fd5eba65462c3d"></a> `difference_type`。`difference_type` 在编译时由 `storage_type` 的 `difference_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L64)

<a id="body-90acf8fe3bfb0e"></a> `difference_type`。`difference_type` 在编译时由 `super_t` 的 `difference_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/offset_iterator.h#L92)

<a id="body-d082d1bfe5aff6"></a> `difference_type`。`difference_type` 在编译时由 `super_t` 的 `difference_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_adaptor.h#L151)

<a id="body-71b9ef184e5473"></a> `empty_problem_init_t`。`single_tile_policy_t` 在编译时由 `ChainedPolicyT::ActivePolicy` 的 `SingleTilePolicy` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L459)

<a id="body-7834066284aefa"></a> `false_type`。`false_type` 在编译时由 `::cuda::std` 的 `false_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits.h#L42)

<a id="body-8aaa9b284d11cc"></a> `forward_host_iterator_tag`。`forward_host_iterator_tag` 在编译时由 `::cuda::std` 的 `forward_iterator_tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_categories.h#L166)

<a id="body-ba75b737f72a63"></a> `fp16_traits`。`PackedType` 在编译时由 `traits` 的 `packed_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fp4_kv_quantization.cu#L174)

<a id="body-bef5044be252f1"></a> `fp8`。`fp8` 在编译时由 `cutlass` 的 `float_e4m3_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/defines.h#L7)

<a id="body-7efd6685d3f23c"></a> `fp_conv_rank_order`。`fp_conv_rank_order` 在编译时由 `cuda::std` 的 `__fp_conv_rank_order` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/conversion_rank_order.pass.cpp#L27)

<a id="body-c46914681f62aa"></a> `genericMoeGemmKernelLauncher`。`GemmKernel` 通过 `MoeFCGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `GemmKernel_::Mma`, `GemmKernel_::Epilogue`, `GemmKernel_::ThreadblockSwizzle`, `arch`, `GemmKernel_::kGroupScheduleMode`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L160)

<a id="body-b6762ccadf2dba"></a> `group_gemm`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `ColumnMajor` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm.cuh#L30)

<a id="body-762fc7308492e5"></a> `group_gemm`。`WEIGHT_LAYOUT` 在编译时由 `cutlass::layout` 的 `RowMajor` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm.cuh#L33)

<a id="body-579b38f2e48c4b"></a> `has_unique_value_overload`。`extent_index_type` 在编译时由 `ExtentType` 的 `index_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_for_each.cuh#L150)

<a id="body-dca780dbb37182"></a> `has_unique_value_overload`。`extent_index_type` 在编译时由 `ExtentType` 的 `index_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_for_each.cuh#L173)

<a id="body-29d293cb86588b"></a> `has_unique_value_overload`。`extent_index_type` 在编译时由 `ExtentType` 的 `index_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_for_each.cuh#L202)

<a id="body-393ea5341f8dd6"></a> `host_tag`。`host_tag` 在编译时由 `thrust` 的 `host_system_tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_minimum_system.cu#L23)

<a id="body-7ab9c5156e7025"></a> `hyperloglog_ref`。`register_type` 在编译时由 `__impl_type` 的 `__register_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/hyperloglog_ref.cuh#L63)

<a id="body-c09608f2e2f3e6"></a> `incrementable`。`incrementable` 在编译时由 `::cuda::std` 的 `ptrdiff_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/discard_iterator.h#L39)

<a id="body-387fc562f26ec6"></a> `index_t`。`index_t` 在编译时由 `Base` 的 `index_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L117)

<a id="body-f25455ace77680"></a> `input_host_iterator_tag`。`input_host_iterator_tag` 在编译时由 `::cuda::std` 的 `input_iterator_tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_categories.h#L138)

<a id="body-ec6d3131468bda"></a> `input_t`。`input_t` 在编译时由 `Base` 的 `input_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L112)

<a id="body-4ce77c4bc0e37e"></a> `iterator`。`iterator` 在编译时由 `storage_type` 的 `iterator` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L67)

<a id="body-7e7198931c9482"></a> `kernel`。`HostTensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Element`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L446)

<a id="body-edaeb0b85e93de"></a> `kernel`。`HostTensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Element`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L446)

<a id="body-ad7f0c4947c68f"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `T`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L363)

<a id="body-a8c02948be054e"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `T`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L363)

<a id="body-18a71669ff452c"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L114)

<a id="body-b4cd59e51a3002"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L172)

<a id="body-dccfbb8af2c113"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L230)

<a id="body-825de8fff7c1a2"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L290)

<a id="body-8cec1aad6f8cc0"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L114)

<a id="body-9359a4606152f7"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L172)

<a id="body-bceec3d8a13543"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L230)

<a id="body-029b41ed3b971e"></a> `kernel`。`Tensor` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::half_t`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/functional.cu#L290)

<a id="body-36bd4f02283aac"></a> `kernels`。`profiler_backend` 在编译时由 `CUTLASS_MOE_GEMM_KERNELS_NAMESPACE` 的 `GemmProfilerBackend` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/flashinfer_cutlass_fused_moe_binding.cu#L41)

<a id="body-3b52ba476e20bf"></a> `latch_wait`。`async` 在编译时由 `cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/latch.pass.cpp#L51)

<a id="body-11765fb9ebc209"></a> `layout`。`PitchLinearShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `Contiguous`, `Strided`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/pitch_linear.h#L55)

<a id="body-a4cc759774f737"></a> `layout`。`PitchLinearShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `Contiguous`, `Strided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/pitch_linear.h#L45)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
