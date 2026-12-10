# PORTABLE · 类型如何绑定到实现（35）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-065f5e3255313d"></a> `layout`。`PitchLinearShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `Contiguous`, `Strided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/pitch_linear.h#L45)

<a id="body-0afd255e765f9a"></a> `merge_sort_vsmem_helper_t`。`default_block_sort_agent_t` 在编译时由 `block_sort_helper_t` 的 `default_agent_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_merge_sort.cuh#L75)

<a id="body-2973b16d9b78c7"></a> `merge_sort_vsmem_helper_t`。`fallback_block_sort_agent_t` 在编译时由 `block_sort_helper_t` 的 `fallback_agent_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_merge_sort.cuh#L76)

<a id="body-7b4cba44a5fdfc"></a> `off_type`。`off_type` 在编译时由 `` 的 `off_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/cufile_ref.cuh#L39)

<a id="body-3267d659ecc01c"></a> `op_t`。`op_t` 在编译时由 `cub::detail` 的 `arg_min` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/argmin.cu#L15)

<a id="body-23349ac23ee9c6"></a> `operation_state_concept`。`operation_state_concept` 在编译时由 `ex` 的 `operation_state_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/common/dummy_scheduler.cuh#L39)

<a id="body-84e232433ce8f3"></a> `output_host_iterator_tag`。`output_host_iterator_tag` 在编译时由 `::cuda::std` 的 `output_iterator_tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_categories.h#L152)

<a id="body-155761b2567130"></a> `output_t`。`output_t` 在编译时由 `Base` 的 `output_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L116)

<a id="body-770503778e4c08"></a> `pointer`。`pointer` 在编译时由 `storage_type` 的 `pointer` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L59)

<a id="body-16e3d1beb4d1f7"></a> `policy_selector_from_hub`。`ap_single_tile` 在编译时由 `ap` 的 `SingleTilePolicy` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L120)

<a id="body-5db4c52c95b832"></a> `policy_t`。`block_offset_t` 在编译时由 `std` 的 `uint32_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L161)

<a id="body-b0c65080ae7093"></a> `random_access_host_iterator_tag`。`random_access_host_iterator_tag` 在编译时由 `::cuda::std` 的 `random_access_iterator_tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_categories.h#L194)

<a id="body-40c089726cc0a4"></a> `reference`。`reference` 在编译时由 `Array` 的 `reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/aligned_buffer.h#L84)

<a id="body-a3bc6629ffbe61"></a> `reference`。`reference` 在编译时由 `Array` 的 `reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/aligned_buffer.h#L84)

<a id="body-302a3795d20a6a"></a> `reference`。`reference` 在编译时由 `Array` 的 `reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/aligned_buffer.h#L84)

<a id="body-f411b492c7a68d"></a> `reference`。`reference` 在编译时由 `storage_type` 的 `reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L61)

<a id="body-f6e81c685cc095"></a> `reference`。`reference` 在编译时由 `super_t` 的 `reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/constant_iterator.h#L115)

<a id="body-bc7aafe297576b"></a> `reference`。`reference` 在编译时由 `super_t` 的 `reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_adaptor.h#L149)

<a id="body-ae2d671bc86daa"></a> `reference`。`reference` 在编译时由 `super_t` 的 `reference` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/discard_iterator.h#L111)

<a id="body-e19e0bb7d4aaff"></a> `residual_t`。`residual_t` 在编译时由 `Base` 的 `residual_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L113)

<a id="body-df62c01daee55e"></a> `result_type`。`result_type` 在编译时由 `LinearCongruentialEngine` 的 `result_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/random/detail/linear_congruential_engine_discard.h#L74)

<a id="body-5cdc4eb08e546f"></a> `result_type`。`result_type` 在编译时由 `base_type` 的 `result_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/random/discard_block_engine.h#L83)

<a id="body-3bd9c91dec0f4a"></a> `result_type`。`result_type` 在编译时由 `std` 的 `size_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/Counter.h#L87)

<a id="body-0eb8a6a98aa789"></a> `scheduler_concept`。`scheduler_concept` 在编译时由 `ex` 的 `scheduler_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/common/dummy_scheduler.cuh#L81)

<a id="body-b63a096fc7bcb1"></a> `sender_concept`。`sender_concept` 在编译时由 `ex` 的 `sender_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_trampoline_scheduler.cu#L31)

<a id="body-fd8942ede4cc7e"></a> `sender_concept`。`sender_concept` 在编译时由 `ex` 的 `sender_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/common/dummy_scheduler.cuh#L56)

<a id="body-6f283e1d05ff9d"></a> `size_type`。`size_type` 在编译时由 `storage_type` 的 `size_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L63)

<a id="body-3e808ba113f804"></a> `smxx`。在 `run_flash_mla_combine_kernel` 实例中显式绑定 `cutlass::bfloat16_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L215)

<a id="body-8c2ae4124c898b"></a> `smxx`。在 `run_flash_mla_combine_kernel` 实例中显式绑定 `cutlass::half_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/smxx/decode/combine/combine.cu#L218)

<a id="body-41436780cd0716"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 1, 4, 4, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1020)

<a id="body-390d760f17ef22"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 1, 4, 4, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1020)

<a id="body-0da3aa267045e3"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 2, 4, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L602)

<a id="body-b1b74657d69b2a"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 2, 4, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L602)

<a id="body-ee4dcbd72028d0"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 2, 4, 4, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L833)

<a id="body-1753c51ff5989c"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 2, 4, 4, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L833)

<a id="body-c5e25725324e6f"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 8, 2, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 8, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L249)

<a id="body-7e6bfecf1df645"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<128, 8, 2, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 8, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L249)

<a id="body-67ff5c2710f500"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<256, 2, 4, 2, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L719)

<a id="body-2ec9e8385ad617"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<256, 2, 4, 2, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L719)

<a id="body-394f54183c4cc7"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<256, 8, 2, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 8, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L369)

<a id="body-3b3a3ba29cf649"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<256, 8, 2, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 8, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L369)

<a id="body-04a1a1543284e7"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<64, 1, 4, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L903)

<a id="body-09106086b618b8"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<64, 1, 4, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L903)

<a id="body-3d62c450a077b7"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<64, 2, 4, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L486)

<a id="body-9f6876857661ae"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<64, 2, 4, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 4, 2, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L486)

<a id="body-946f7cd5eae868"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 8, 1, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L132)

<a id="body-c7ea869a91db19"></a> `threadblock`。`ThreadMap` 通过 `OutputTileOptimalThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`, `cutlass::epilogue::threadblock::OutputTileShape<1, 8, 1, 1, 8>`, `kThreads`, `kElementsPerAccess`, `cutlass::sizeof_bits<Element>::value`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L132)

<a id="body-f90990a9859729"></a> `tkc`。`EpilogueSchedule` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `std::is_same_v<KernelSchedule, cutlass::gemm::KernelPtrArrayTmaWarpSpecializedPingpong>`, `cutlass::epilogue::PtrArrayTmaWarpSpecializedPingpong`, `cutlass::epilogue::PtrArrayTmaWarpSpecializedCooperative`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L139)

<a id="body-a5289617e0f5c1"></a> `tkc`。`KernelSchedule` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `std::is_same_v<MainloopScheduleType, cutlass::gemm::KernelTmaWarpSpecializedPingpong>`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedPingpong`, `cutlass::gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L135)

<a id="body-3424ae07bcd953"></a> `token_iterator`。`token_iterator` 在编译时由 `TokenVector` 的 `const_iterator` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/command_line.h#L288)

<a id="body-35eea30bcd45de"></a> `token_iterator`。`token_iterator` 在编译时由 `TokenVector` 的 `const_iterator` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/command_line.h#L287)

<a id="body-fe784aa8e533dd"></a> `token_iterator`。`token_iterator` 在编译时由 `TokenVector` 的 `const_iterator` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/command_line.h#L276)

<a id="body-26fc79be2f8c64"></a> `token_iterator`。`token_iterator` 在编译时由 `TokenVector` 的 `const_iterator` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/command_line.h#L287)

<a id="body-0f71a502ef8552"></a> `transac_bar_t`。`transac_bar_t` 在编译时由 `cutlass::arch` 的 `ClusterTransactionBarrier` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/defines.h#L8)

<a id="body-4bb3507aeeb104"></a> `true_type`。`true_type` 在编译时由 `::cuda::std` 的 `true_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits.h#L41)

<a id="body-6f3b342feaa254"></a> `type`。`type` 在编译时由 `Else` 的 `type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits.h#L78)

<a id="body-e8f8923c8e14e4"></a> `type`。`type` 在编译时由 `T` 的 `type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits.h#L87)

<a id="body-4cb8085e34701b"></a> `type`。`type` 在编译时由 `Then` 的 `type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits.h#L72)

<a id="body-c6eed7638db36d"></a> `value_type`。`value_type` 在编译时由 `storage_type` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.h#L58)

<a id="body-2a8be1269d38c4"></a> `value_type`。`value_type` 在编译时由 `super_t` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/constant_iterator.h#L116)

<a id="body-5d5c91bcbe239f"></a> `value_type`。`value_type` 在编译时由 `super_t` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/discard_iterator.h#L112)

<a id="body-2d6ed7401a8866"></a> `weight_t`。`weight_t` 在编译时由 `Base` 的 `weight_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln_kernel_traits.h#L114)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
