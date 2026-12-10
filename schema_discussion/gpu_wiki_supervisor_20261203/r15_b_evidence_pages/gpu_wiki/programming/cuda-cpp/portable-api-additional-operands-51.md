# PORTABLE · 算法实参和分发对象（51）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-d0c0315d98fa1b3"></a> `radix_sort_keys`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L74)

<a id="operand-8c14aee75ed0c9f"></a> `radix_sort_keys`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `value_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L75)

<a id="operand-a2e53b5b03f6783"></a> `radix_sort_reference`。按索引从源范围收集并依次写出。实参 `h_permutation.cbegin(), h_permutation.cend(), h_keys.cbegin(), result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L284)

<a id="operand-ef5beeb24c2f797"></a> `radix_sort_reference`。按索引从源范围收集并依次写出。实参 `h_permutation.cbegin(), h_permutation.cend(), thrust::make_zip_iterator(h_keys.cbegin(), h_values.cbegin()), thrust::make_zip_iterator(result.first.begin(), result.second.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L308)

<a id="operand-d8547b423f2c6a5"></a> `radix_sort_values`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/pairs.cu#L48)

<a id="operand-390b531860151af"></a> `radix_sort_values`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `value_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/pairs.cu#L49)

<a id="operand-6fe785351fb9edf"></a> `radix_sort_values`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/pairs.cu#L81)

<a id="operand-de82b19e78e8b34"></a> `radix_sort_values`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `value_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/pairs.cu#L82)

<a id="operand-e275012a7018660"></a> `random_complex_samples`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L190)

<a id="operand-d687f52c826a6cd"></a> `random_complex_samples`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L193)

<a id="operand-bf0736c4b1d26d5"></a> `random_integers`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `THRUST_NS_QUALIFIER::counting_iterator{0u}, THRUST_NS_QUALIFIER::counting_iterator{static_cast<unsigned int>(N)}, vec.begin(), generate_random_integer<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/random.h#L70)

<a id="operand-a5bd046a599861f"></a> `random_samples`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `THRUST_NS_QUALIFIER::counting_iterator{0u}, THRUST_NS_QUALIFIER::counting_iterator{static_cast<unsigned int>(N)}, vec.begin(), generate_random_sample<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/random.h#L89)

<a id="operand-10f74a5bc50aba7"></a> `range`。定位首个不小于目标值的元素。实参 `thrust::seq, first2, last2, raw_reference_cast(*mid1), comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/merge.h#L73)

<a id="operand-88bddb7365cbd33"></a> `range`。定位首个大于目标值的元素。实参 `thrust::seq, first1, last1, raw_reference_cast(*mid2), comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/merge.h#L78)

<a id="operand-f8a15a711d4b446"></a> `range`。定位首个不小于目标值的元素。实参 `thrust::seq, keys_first2, keys_last2, raw_reference_cast(*mid1), comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/merge.h#L177)

<a id="operand-442871a2424d669"></a> `range`。定位首个大于目标值的元素。实参 `thrust::seq, keys_first1, keys_last1, raw_reference_cast(*mid2), comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/merge.h#L182)

<a id="operand-7fc5162a2699b31"></a> `ranges_overlap`。在断言启用情况下检查传入布尔条件。实参 `__lhs_begin <= __lhs_end, "lhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L73)

<a id="operand-d3bdee665721d12"></a> `ranges_overlap`。在断言启用情况下检查传入布尔条件。实参 `__rhs_begin <= __rhs_end, "rhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L74)

<a id="operand-e89cfed4ec5e13f"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&auxComms, commsData->nComms`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1031)

<a id="operand-9eba35ffbba898f"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&auxCommRanks, maxCommSize`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1043)

<a id="operand-bd02903671a3a4c"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&peerIdxConv, coll->nPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1047)

<a id="operand-c621718df0cbb98"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&valCounts, commsData->nComms`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1200)

<a id="operand-769897cbec6454f"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&peerNvmlDevs, coll->nPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1229)

<a id="operand-0fac6cb1052ad7e"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&auxPeersBuf, nPeersMissing`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1287)

<a id="operand-389a8c759c931a0"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&auxPeersBuf, nRasDeadPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1350)

<a id="operand-bd7a7d196089ac1"></a> `rasClientRunComms`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&collOpCounts, comm->commNRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1467)

<a id="operand-f1a21c1f3e8acec"></a> `rasClientRunConns`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&peersBuf, missing`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L885)

<a id="operand-edb5c601a0db1d0"></a> `rasClientRunInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&auxRasPeers, nRasPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L658)

<a id="operand-eed99b0a15f1608"></a> `rasCollCommsInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `(char**)&req, newSize`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L653)

<a id="operand-1182fdd0fd41586"></a> `rasCollCommsInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `pData, *pNData`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L678)

<a id="operand-197fd394c95a0ef"></a> `rasCollCommsInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&peersReSorted, nRasPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L742)

<a id="operand-f3116abc2c1b664"></a> `rasCollCommsMerge`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `(char**)&newData, nNewData`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L824)

<a id="operand-00344dee4c97430"></a> `rasCollConnsInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `pData, *pNData`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L540)

<a id="operand-f50966d4179e9ca"></a> `rasDeadPeersUpdate`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&newPeers, nNewPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L858)

<a id="operand-c6a4464b6bbc7a0"></a> `rasLinkConnAdd`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&linkConn, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L1307)

<a id="operand-fd7fe65a5236570"></a> `rasLinkConnAddExternal`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&linkConn, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/rasnet.cc#L1450)

<a id="operand-9508352a5513199"></a> `rasLinkReinitConns`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&link->conns, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L693)

<a id="operand-90a3fdd85231e67"></a> `rasMsgAlloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `(char**)&meta, offsetof(struct rasMsgMeta, msg) + msgLen`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/ras.cc#L282)

<a id="operand-0fe36c9496c380c"></a> `rasMsgRecv`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `(char**)&sock->recvMsg, sock->recvLength`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/ras.cc#L373)

<a id="operand-8e394b499625dc4"></a> `rasNetSendCollReq`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&coll->peers, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L125)

<a id="operand-bcb9953d163ec25"></a> `rasOutReset`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&rasOutBuffer, RAS_OUT_INCREMENT`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1808)

<a id="operand-c3432f770472bac"></a> `rasPeersUpdate`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&newRasPeers, newNRasPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L238)

<a id="operand-f57ccd77d0a0691"></a> `rasRanksConvertToPeers`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `rankPeers, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L123)

<a id="operand-076ebc3e5ffdeeb"></a> `read_statistics_file`。在断言启用情况下检查传入布尔条件。实参 `!is_calibrating(), "Cannot calibrate if we read task statistics from a file."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/task_statistics.cuh#L170)

<a id="operand-3f6d39f0f68938e"></a> `recurrent_kda_decode_kernel`。计算自然指数。实参 `gALog[query_head_idx].to(cutlass.Float32), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L687)

<a id="operand-23142e819d83cac"></a> `recurrent_kda_decode_vtile_kernel`。计算自然指数。实参 `gALog[query_head_idx].to(cutlass.Float32), fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1189)









<a id="operand-12f07b953d21782"></a> `reduce`。以当前初始值和运算归约输入范围。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/reduce.inl#L212)

<a id="operand-79fa95bf5f8ee0c"></a> `reduce`。以当前初始值和运算归约输入范围。实参 `select_system(system), first, last, init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/reduce.inl#L225)

<a id="operand-e04aeaf1b3a344a"></a> `reduce`。以当前初始值和运算归约输入范围。实参 `select_system(system), first, last, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/reduce.inl#L238)

<a id="operand-c8d4942c018e76a"></a> `reduce`。以当前初始值和运算归约输入范围。实参 `exec, first, last, init, ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L40)

<a id="operand-e92d81a1186b9b4"></a> `reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `select_system(system1, system2, system3, system4), keys_first, keys_last, values_first, keys_output, values_output`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/reduce.inl#L304)

<a id="operand-6376db9e899af47"></a> `reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `select_system(system1, system2, system3, system4), keys_first, keys_last, values_first, keys_output, values_output, binary_pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/reduce.inl#L334)

<a id="operand-0a6d52ed26963d6"></a> `reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `select_system(system1, system2, system3, system4), keys_first, keys_last, values_first, keys_output, values_output, binary_pred, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/reduce.inl#L372)

<a id="operand-a87f65dd4232345"></a> `reduce_by_key`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, keys_first, keys_last - 1, keys_first + 1, head_flags.begin() + 1, ::cuda::std::not_fn(binary_pred)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L92)

<a id="operand-ae863d04f1e9b02"></a> `reduce_by_key`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, keys_first, keys_last - 1, keys_first + 1, tail_flags.begin(), ::cuda::std::not_fn(binary_pred)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L98)

<a id="operand-1266571897fa8f6"></a> `reduce_by_key`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `exec, tail_flags.begin(), tail_flags.end(), scanned_tail_flags.begin(), FlagType(0), ::cuda::std::plus<FlagType>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L113)

<a id="operand-82f0baf150369a9"></a> `reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `exec, keys_first, keys_last, values_first, keys_output, values_output, ::cuda::std::equal_to<KeyType>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L143)

<a id="operand-2799baf3f6da181"></a> `reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `exec, keys_first, keys_last, values_first, keys_output, values_output, binary_pred, ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L167)

<a id="operand-8741971b452faf0"></a> `reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `exec, keys_first, keys_last, values_first, keys_output, values_output, binary_pred, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/omp/detail/reduce_by_key.h#L44)

<a id="operand-78e7c5cf2309caf"></a> `reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::seq, keys_first, keys_last, values_first, keys_result, values_result, binary_pred, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/reduce_by_key.h#L299)

<a id="operand-ccb5430ca48899f"></a> `reduce_by_key`。做包含当前位置元素的前缀扫描。实参 `thrust::seq, interval_output_offsets.begin() + 1, interval_output_offsets.end(), interval_output_offsets.begin() + 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/reduce_by_key.h#L330)

<a id="operand-79ffaf76c4b2ef5"></a> `reduce_by_key_with_carry`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::seq, keys_first, keys_last, values_first, keys_output, values_output, binary_pred, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/reduce_by_key.h#L111)

<a id="operand-ab7bcaf10e7617e"></a> `reduce_into`。以当前初始值和运算归约输入范围。实参 `exec, first, last, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L82)

<a id="operand-11a6a8bbad2277b"></a> `reference_sort_keys`。按索引从源范围收集并依次写出。实参 `h_permutation.cbegin(), h_permutation.cend(), h_keys.cbegin(), result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom.cu#L125)

<a id="operand-6094829499ec61e"></a> `reference_sort_pairs`。按索引从源范围收集并依次写出。实参 `h_permutation.cbegin(), h_permutation.cend(), thrust::make_zip_iterator(h_keys.cbegin(), h_values.cbegin()), thrust::make_zip_iterator(result_keys.begin(), result_values.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom.cu#L142)

<a id="operand-3bffc5a153b5af6"></a> `registrationCheck`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&bufInfo, comm->nRanks * 2`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/argcheck.cc#L71)

<a id="operand-8f537c932982fb7"></a> `release`。在断言启用情况下检查传入布尔条件。实参 `!resources_released, "Resources have already been released on this context"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/ctx_resource.cuh#L88)

<a id="operand-2c553f90a82270a"></a> `release`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaStreamAddCallback(stream, release_lambda, callback_list, 0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/ctx_resource.cuh#L126)

<a id="operand-6fe836196728f81"></a> `remove_if`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `select_system(system), first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/remove.inl#L161)

<a id="operand-37e7e9fff8b178e"></a> `remove_if`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `select_system(system1, system2), first, last, stencil, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/remove.inl#L176)

<a id="operand-a666098077f1f4c"></a> `return_temporary_buffer`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `sizeof(T) * n, sizeof(value_type)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/execute_with_allocator.h#L59)

<a id="operand-c1135e58f6f05e3"></a> `reverse`。将范围内元素按逆序排列。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/reverse.inl#L69)

<a id="operand-e9be09fe2547603"></a> `ringAllInfo`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ringData, nRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L625)

<a id="operand-91eb3797371ccb9"></a> `ring_varlen_config`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `seq_lens_q, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L217)

<a id="operand-dda40b3be5c6e5c"></a> `ring_varlen_config`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `seq_lens_kv, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L219)

<a id="operand-1a69a1dcc5fc82e"></a> `run`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `c.to(dtype=torch.float32), ref, atol=tolerance, rtol=0.001`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1987)

<a id="operand-fd0327c33e24fe0"></a> `run`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphLaunch(*eg, stream)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/algorithm.cuh#L288)

<a id="operand-d1e245c64e77e1d"></a> `run`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/ctx_mismatch.cu#L50)

<a id="operand-ce5121c46656c04"></a> `run`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/data_interface_mismatch.cu#L60)

<a id="operand-3da1ed5d64a7c16"></a> `run`。在断言启用情况下检查传入布尔条件。实参 `res_sum == 0, "Invalid result"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/parallel_for/empty_shape_reduce.cu#L39)

<a id="operand-8122bf2cb9e88f8"></a> `run`。在断言启用情况下检查传入布尔条件。实参 `res_max == ::std::numeric_limits<int>::lowest(), "Invalid result"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/parallel_for/empty_shape_reduce.cu#L40)

<a id="operand-43ad8ad2348da82"></a> `run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0, 1, 2, 3, 4, 5], dtype=torch.int64, device=device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single.py#L46)

<a id="operand-187f107d4cf0fec"></a> `run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[10, 11, 12, 13, 14, 15, 16, 17, 18], dtype=torch.int64, device=device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single.py#L50)

<a id="operand-17046aa0617d1de"></a> `run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[20, 21, 22, 23, 24], dtype=torch.int64, device=device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single.py#L56)

<a id="operand-65fde9d19356d91"></a> `run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[30, 31, 32, 33, 34, 35, 36], dtype=torch.int64, device=device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single.py#L60)

<a id="operand-f1510b9716fa1b8"></a> `runCuFileOp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `nixl_status_t`。 [源中调用或条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gds_mt/gds_mt_backend.cpp#L129)

<a id="operand-8f46ca1e3a106f1"></a> `runPostTopKPipeline`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `data.mPtrExpertCounts != nullptr, "When #tokens is large, `mPtrExpertCounts` is a required input."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_routing_common.cu#L124)

<a id="operand-632d16256e24c10"></a> `run_dynamic`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphLaunch(*eg, stream)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/algorithm.cuh#L342)

<a id="operand-976a3580a4949dd"></a> `run_in_graph`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddChildGraphNode(&c, graph, nullptr, 0, *inner_graph)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/algorithm.cuh#L107)

<a id="operand-c7b37ae1de31718"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `x`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L357)

<a id="operand-c745b2642d9994c"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.size(1) == nheads, "x.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L360)

<a id="operand-665aeff5d2f926e"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.size(2) == dim, "x.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L361)

<a id="operand-95106e37cdca977"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.stride(1) == dim, "x.stride(1) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L363)

<a id="operand-e5a9071fcea1620"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `cache_steps >= 1, "cache_steps must be >= 1 in varlen mode (specifies max_seqlen)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L365)

<a id="operand-0c8a29f9f43563c"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.size(2) == nheads, "x.size(2) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L372)

<a id="operand-994bdb243dc4af0"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.size(3) == dim, "x.size(3) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L373)

<a id="operand-0d73ee23d301d90"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `x.stride(2) == dim, "x.stride(2) must equal dim, got ", x.stride(2), " expected ", dim`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L375)

<a id="operand-6e1f94cad357ba7"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `state_cache_size >= batch, "state.size(0) must be >= batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L381)

<a id="operand-a486eaa01a8c86b"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `nheads % ngroups == 0, "nheads must be divisible by ngroups"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L382)

<a id="operand-f3451e6ff2ca26b"></a> `run_selective_state_update_mtp`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `dt`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L385)

<a id="operand-7c1a1393c9db0b6"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.size(1) == nheads, "dt.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L388)

<a id="operand-beb57e3a16fb0ff"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.stride(1) == 1, "dt.stride(1) must be 1"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L389)

<a id="operand-2da3f2bb289827a"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.stride(2) == 0, "dt.stride(2) must be 0 (broadcasted)"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L390)

<a id="operand-1553aeef813a2f2"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.size(0) == batch, "dt.size(0) must equal batch"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L393)

<a id="operand-471da316e27a43a"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.size(1) == ntokens_mtp, "dt.size(1) must equal ntokens_mtp"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L394)

<a id="operand-6b9b0c810faaf17"></a> `run_selective_state_update_mtp`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt.size(2) == nheads, "dt.size(2) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L395)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
