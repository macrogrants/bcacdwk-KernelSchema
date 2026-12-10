# PORTABLE · 调用与编译的必要条件（14）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-c6665579af56d5"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [ell_predicated_tile_access_iterator.h 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L111)

<a id="read-2bb6b1647a716b"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator.h 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L104)

<a id="read-5e67160ec7022e"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [ell_predicated_tile_access_iterator.h 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L111)

<a id="read-d29cf3774a898a"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator.h 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L104)

<a id="read-865992546b417b"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator_2dthreadtile.h 第 114 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L114)

<a id="read-b0880be9f45cc5"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator_2dthreadtile.h 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L114)

<a id="read-d8e92215a3234f"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator_triangular_matrix.h 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L129)

<a id="read-f9c0a58ddd851e"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator_2dthreadtile.h 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L114)

<a id="read-f051498d466347"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator.h 第 104 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L104)

<a id="read-a6d3d093055cf1"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [ell_predicated_tile_access_iterator.h 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L111)

<a id="read-b80377474ccb50"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator.h 第 104 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L104)

<a id="read-0c4818550d6560"></a> `kPredicateWordCount <= 4`。该模板的必要谓词：`kPredicateWordCount` 最大为 `4`。 [predicated_tile_access_iterator_triangular_matrix.h 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L129)

<a id="read-6e1a588c2f0ae2"></a> `kPredicatesPerByte <= 8`。该模板的必要谓词：`kPredicatesPerByte` 最大为 `8`。 [predicate_vector.h 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/predicate_vector.h#L125)

<a id="read-b42825da75d50a"></a> `kPredicatesPerByte <= 8`。该模板的必要谓词：`kPredicatesPerByte` 最大为 `8`。 [predicate_vector.h 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/predicate_vector.h#L126)

<a id="read-e580788dc747f3"></a> `kPredicatesPerByte <= 8`。该模板的必要谓词：`kPredicatesPerByte` 最大为 `8`。 [predicate_vector.h 第 126 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/predicate_vector.h#L126)

<a id="read-c5d702b723f91a"></a> `kPredicatesPerByte <= 8`。该模板的必要谓词：`kPredicatesPerByte` 最大为 `8`。 [predicate_vector.h 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/predicate_vector.h#L124)

<a id="read-0034b3e7d42ec8"></a> `kPredicatesPerByte <= 8`。该模板的必要谓词：`kPredicatesPerByte` 最大为 `8`。 [predicate_vector.h 第 124 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/predicate_vector.h#L124)

<a id="read-f85e11ba08f38c"></a> `kRank == R`。该模板的必要谓词：`kRank` 必须等于 `R`。 [coord.h 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/coord.h#L105)

<a id="read-0b5d6da638353c"></a> `kRank == R`。该模板的必要谓词：`kRank` 必须等于 `R`。 [coord.h 第 105 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/coord.h#L105)

<a id="read-cb59e29069bb4c"></a> `kThreadCount == 128`。该模板的必要谓词：`kThreadCount` 必须等于 `128`。 [epilogue_with_scaling_factor.h 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L99)

<a id="read-464413bf5cb2f9"></a> `kThreadCount == 128`。该模板的必要谓词：`kThreadCount` 必须等于 `128`。 [epilogue_with_scaling_factor.h 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L99)

<a id="read-e1b7df2bb3f9b9"></a> `kThreadsPerCol == 16`。该模板的必要谓词：`kThreadsPerCol` 必须等于 `16`。 [epilogue_with_scaling_factor.h 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L97)

<a id="read-85c7a10cd5faa9"></a> `kThreadsPerCol == 16`。该模板的必要谓词：`kThreadsPerCol` 必须等于 `16`。 [epilogue_with_scaling_factor.h 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L97)

<a id="read-38a38ea8cb1ce6"></a> `kThreadsPerRow == 8`。该模板的必要谓词：`kThreadsPerRow` 必须等于 `8`。 [epilogue_with_scaling_factor.h 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L98)

<a id="read-c9233ff3dfce97"></a> `kThreadsPerRow == 8`。该模板的必要谓词：`kThreadsPerRow` 必须等于 `8`。 [epilogue_with_scaling_factor.h 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L98)

<a id="read-0e39b1870d6356"></a> `kVectorSize == kThreadsPerCol`。该模板的必要谓词：`kVectorSize` 必须等于 `kThreadsPerCol`。 [epilogue_with_scaling_factor.h 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L87)

<a id="read-be744eb9e92d2b"></a> `kVectorSize == kThreadsPerCol`。该模板的必要谓词：`kVectorSize` 必须等于 `kThreadsPerCol`。 [epilogue_with_scaling_factor.h 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_scaling_factor.h#L87)

<a id="read-b097c11281ce00"></a> `k_cache.dtype != quantize_dtype or v_cache.dtype != quantize_dtype`。当 （`k_cache.dtype` 不等于 `quantize_dtype`） 或 （`v_cache.dtype` 不等于 `quantize_dtype`） 成立时，拒绝或抛错。 [rope.py 第 1692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1692)

<a id="read-5c0f834be44c5e"></a> `k_cache.ndim != 4 or v_cache.ndim != 4`。当 （`k_cache.ndim` 不等于 `4`） 或 （`v_cache.ndim` 不等于 `4`） 成立时，拒绝或抛错。 [rope.py 第 1697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/rope.py#L1697)

<a id="read-2173bde7b40868"></a> `kernel_filter_re.search(kernel_name) is not None`。当 `kernel_filter_re.search(kernel_name)` 对象不同于 `None` 成立时，返回 True。 [manifest.py 第 608 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/manifest.py#L608)

<a id="read-6fb60a87c33b2c"></a> `kernel_filter_re.search(kernel_name) is not None`。当 `kernel_filter_re.search(kernel_name)` 对象不同于 `None` 成立时，返回 True。 [manifest.py 第 608 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/manifest.py#L608)

<a id="read-df4829038fb56d"></a> `kernel_filter_re.search(kernel_name) is not None`。当 `kernel_filter_re.search(kernel_name)` 对象不同于 `None` 成立时，返回 True。 [manifest.py 第 608 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/manifest.py#L608)

<a id="read-a93f3cf4c26d53"></a> `kernel_schedule == KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120` 成立时，返回 True。 [generator.py 第 9860 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L9860)

<a id="read-373bd2edb277b3"></a> `kernel_schedule == KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120` 成立时，返回 True。 [generator.py 第 10958 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L10958)

<a id="read-7a54463056a94b"></a> `kernel_schedule == KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.Mxf8f6f4TmaWarpSpecializedPingpongSm120` 成立时，返回 True。 [generator.py 第 10958 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L10958)

<a id="read-4b15fc7a3cded5"></a> `kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120` 成立时，返回 True。 [generator.py 第 11679 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11679)

<a id="read-b0819b313f0220"></a> `kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120` 成立时，返回 True。 [generator.py 第 11385 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11385)

<a id="read-5ac6303a1a161e"></a> `kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120` 成立时，返回 True。 [generator.py 第 11646 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11646)

<a id="read-54275fbb30297c"></a> `kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120` 成立时，返回 True。 [generator.py 第 11385 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11385)

<a id="read-52a882bac21f98"></a> `kernel_schedule == KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120`。当 `kernel_schedule` 等于 `KernelScheduleType.SparseNvf4TmaWarpSpecializedSm120` 成立时，返回 True。 [generator.py 第 11656 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11656)

<a id="read-5f70f91dfc06d5"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 10261 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10261)

<a id="read-5502b4df405d7a"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 10266 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/generator.py#L10266)

<a id="read-30d1e43b0f1f6d"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11899 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11899)

<a id="read-12005a11a2a11d"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11904 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/generator.py#L11904)

<a id="read-43030f6476a0b3"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11605 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11605)

<a id="read-2e57f08b68b242"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11610 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/python/cutlass_library/generator.py#L11610)

<a id="read-f57b46634d7b07"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11866 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11866)

<a id="read-9d5a60a92e8cf8"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11871 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/python/cutlass_library/generator.py#L11871)

<a id="read-8c6e97553658b5"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11605 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11605)

<a id="read-910277ce78476c"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11610 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_library/generator.py#L11610)

<a id="read-e3a6103bec9280"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11876 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11876)

<a id="read-81ef2ae06db30e"></a> `kernel_scheduler == KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120`。当 `kernel_scheduler` 等于 `KernelScheduleType.BlockwiseTmaWarpSpecializedPingpongSm120` 成立时，转到局部返回分支。 [generator.py 第 11881 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/python/cutlass_library/generator.py#L11881)

<a id="read-51ab44301ee964"></a> `key.shape[head_dim] % ulysses_size != 0`。当 `key.shape[head_dim] % ulysses_size` 不等于 `0` 成立时，拒绝或抛错。 [parallel_wrapper.py 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L292)

<a id="read-f7a0c70793c995"></a> `key_C == C and key_dtype == dtype and (lo <= num_tokens < hi)`。当 （`key_C` 等于 `C`） 且 （`key_dtype` 等于 `dtype`） 且 （`lo` 不超过 `num_tokens` 小于 `hi`） 成立时，转到局部返回分支。 [rmsnorm_silu.py 第 223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/rmsnorm_silu.py#L223)

<a id="read-d54701246401bd"></a> `kind in AGATE_KINDS or re.search(<literal>, text)`。当 （`kind` 属于 `AGATE_KINDS`） 或 （`re.search('(?:^&#124;[ /])agate(?: &#124;$).*(?:eval&#124;profile&#124;check&#124;disassemble&#124;dev&#124;get)', text)`） 成立时，转到局部返回分支。 [runtime_state.py 第 256 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/observability/_internal/runtime_state.py#L256)

<a id="read-630eb28621a077"></a> `kpe_cache.dtype != self._kv_data_type`。当 `kpe_cache.dtype` 不等于 `self._kv_data_type` 成立时，拒绝或抛错。 [_core.py 第 1868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1868)

<a id="read-640f21b22ce808"></a> `kv_cache.device != query.device`。当 `kv_cache.device` 不等于 `query.device` 成立时，拒绝或抛错。 [_core.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L367)

<a id="read-c62b7529f80f5e"></a> `kv_cache.dim() != 4 or kv_cache.shape[1] != 2`。当 （`kv_cache.dim()` 不等于 `4`） 或 （`kv_cache.shape[1]` 不等于 `2`） 成立时，拒绝或抛错。 [prefill.py 第 4648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4648)

<a id="read-21e30c4ee19874"></a> `kv_cache.dtype != torch.uint8`。当 `kv_cache.dtype` 不等于 `torch.uint8` 成立时，拒绝或抛错。 [_core.py 第 467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L467)

<a id="read-cdc39f14885019"></a> `kv_cache.ndim != 4`。当 `kv_cache.ndim` 不等于 `4` 成立时，拒绝或抛错。 [_core.py 第 649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L649)

<a id="read-bb24987b776fd6"></a> `kv_cache.ndim != 4`。当 `kv_cache.ndim` 不等于 `4` 成立时，拒绝或抛错。 [_core.py 第 713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L713)

<a id="read-8f316c104b88ff"></a> `kv_cache.ndim != 4`。当 `kv_cache.ndim` 不等于 `4` 成立时，拒绝或抛错。 [_core.py 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L737)

<a id="read-292a0fb026d44a"></a> `kv_cache.ndim == 3`。当 `kv_cache.ndim` 等于 `3` 成立时，转到局部返回分支。 [_core.py 第 735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L735)

<a id="read-7ad3af770c9020"></a> `kv_data_type not in _SUPPORTED_MLA_KV_DTYPES`。当 `kv_data_type` 不属于 `_SUPPORTED_MLA_KV_DTYPES` 成立时，拒绝或抛错。 [_core.py 第 1604 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1604)

<a id="read-1e94759e13c8e9"></a> `kv_layout == <literal>`。当 `kv_layout` 等于 `'HND'` 成立时，转到局部返回分支。 [utils.py 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L80)

<a id="read-18cd7326d905d3"></a> `kv_layout == <literal>`。当 `kv_layout` 等于 `'HND'` 成立时，转到局部返回分支。 [utils.py 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L98)

<a id="read-42a7fd695f683f"></a> `kv_layout == <literal>`。当 `kv_layout` 等于 `'NHD'` 成立时，拒绝或抛错。 [_core.py 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L707)

<a id="read-8d330e04a7f8c6"></a> `kv_layout == <literal>`。当 `kv_layout` 等于 `'NHD'` 成立时，转到局部返回分支。 [utils.py 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L76)

<a id="read-5bd6b067e91f86"></a> `kv_layout == <literal>`。当 `kv_layout` 等于 `'NHD'` 成立时，转到局部返回分支。 [utils.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L94)

<a id="read-ca04748f87f424"></a> `kv_len.ndim != 1`。当 `kv_len.ndim` 不等于 `1` 成立时，拒绝或抛错。 [_core.py 第 54 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L54)

<a id="read-4c11cbf72de0fc"></a> `kv_lora_rank != 512 or qk_rope_head_dim != 64 or query.size(-1) != 576`。当 （`kv_lora_rank` 不等于 `512`） 或 （`qk_rope_head_dim` 不等于 `64`） 或 （`query.size(-1)` 不等于 `576`） 成立时，拒绝或抛错。 [_core.py 第 563 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L563)

<a id="read-d7dbede43da410"></a> `lay is None and tens is None and (layout is None)`。当 （`lay` 对象是 `None`） 且 （`tens` 对象是 `None`） 且 （`layout` 对象是 `None`） 成立时，拒绝或抛错。 [gemm.py 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/gemm.py#L246)

<a id="read-81691d6252169d"></a> `lay is None and tens is None and (layout is None)`。当 （`lay` 对象是 `None`） 且 （`tens` 对象是 `None`） 且 （`layout` 对象是 `None`） 成立时，拒绝或抛错。 [gemm.py 第 243 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/gemm.py#L243)

<a id="read-fd7fd22d201f7a"></a> `lay is None and tens is None and (layout is None)`。当 （`lay` 对象是 `None`） 且 （`tens` 对象是 `None`） 且 （`layout` 对象是 `None`） 成立时，拒绝或抛错。 [gemm.py 第 246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/gemm.py#L246)

<a id="read-4b28bb6ce67ea8"></a> `layout == <literal>`。当 `layout` 等于 `'kv'` 成立时，转到局部返回分支。 [bench_kda_decode.py 第 79 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_decode.py#L79)

<a id="read-3cbef419afd485"></a> `layout == <literal>`。当 `layout` 等于 `'vk'` 成立时，转到局部返回分支。 [bench_kda_decode.py 第 81 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_decode.py#L81)

<a id="read-b68af5e1bfeec8"></a> `layout == LayoutType.ColumnMajor`。当 `layout` 等于 `LayoutType.ColumnMajor` 成立时，转到局部返回分支。 [shape.py 第 74 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/shape.py#L74)

<a id="read-7f9fa2876ea503"></a> `layout == LayoutType.ColumnMajor`。当 `layout` 等于 `LayoutType.ColumnMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L128)

<a id="read-1e8a7e6c005adc"></a> `layout == LayoutType.ColumnMajor`。当 `layout` 等于 `LayoutType.ColumnMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L133)

<a id="read-59682b1ace28b7"></a> `layout == LayoutType.ColumnMajor`。当 `layout` 等于 `LayoutType.ColumnMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L128)

<a id="read-053d883e3f837a"></a> `layout == LayoutType.ColumnMajor`。当 `layout` 等于 `LayoutType.ColumnMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L133)

<a id="read-3c8f2694129729"></a> `layout == LayoutType.ColumnMajor`。当 `layout` 等于 `LayoutType.ColumnMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L125)

<a id="read-e9f582674bdc1f"></a> `layout == LayoutType.ColumnMajor`。当 `layout` 等于 `LayoutType.ColumnMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 130 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L130)

<a id="read-2834c70221f495"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [shape.py 第 72 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/shape.py#L72)

<a id="read-806dd98225dab6"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [reduction_operation.py 第 127 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/reduction_operation.py#L127)

<a id="read-1252cabec3ff3f"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [reduction_operation.py 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/reduction_operation.py#L130)

<a id="read-838c9b2dd8451c"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L126)

<a id="read-db42703791c046"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_operation.py 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L135)

<a id="read-f92d33d7da430d"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [reduction_operation.py 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/reduction_operation.py#L130)

<a id="read-3a6f9963b1bb2b"></a> `layout == LayoutType.RowMajor`。当 `layout` 等于 `LayoutType.RowMajor` 成立时，转到局部返回分支。 [gemm_testbed.py 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L212)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
