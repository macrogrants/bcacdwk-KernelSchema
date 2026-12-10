# cccl · 按真实参数检查库调用（4）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-372e0386e564c"></a> **`inclusive_scan`**（`::reduce_by_key`）。做包含当前位置元素的前缀扫描。实参 `exec`, `thrust::make_zip_iterator(values_first, head_flags.begin())`, `thrust::make_zip_iterator(values_last, head_flags.end())`, `thrust::make_zip_iterator(scanned_values.begin(), scanned_tail_flags.begin())`, `detail::reduce_by_key_functor<ValueType, FlagType, BinaryFunction>(binary_op)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.inl#L106)

<a id="api-4f5fa10ff8c31"></a> **`inclusive_scan`**（`TestZipIteratorScan::operator()`）。做包含当前位置元素的前缀扫描。实参 `thrust::make_zip_iterator(d_data0.begin(), d_data1.begin())`, `thrust::make_zip_iterator(d_data0.end(), d_data1.end())`, `thrust::make_zip_iterator(d_result0.begin(), d_result1.begin())`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L77)

<a id="api-5e918d8f5cd2e"></a> **`inclusive_scan`**（`TestZipIteratorScan::operator()`）。做包含当前位置元素的前缀扫描。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data1.begin())`, `thrust::make_zip_iterator(h_data0.end(), h_data1.end())`, `thrust::make_zip_iterator(h_result0.begin(), h_result1.begin())`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L72)

<a id="api-bd35f8f3b1052"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_run_length_encode.cu#L294)

<a id="api-189d23611d46f"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `d_keys_in_ptr`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L207)

<a id="api-9030b57c0355e"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `d_keys_in_ptr`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_keys.cu#L148)

<a id="api-d6f1cf6e74ac0"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `d_keys_out_ptr`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L208)

<a id="api-3f52e34d2f1b0"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `d_keys_out_ptr`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_keys.cu#L149)

<a id="api-f3b5792d1d945"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `d_values_out_ptr`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L215)

<a id="api-00fa60a3cbb2d"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `num_items_t{0}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_keys.cu#L178)

<a id="api-f209754861b5f"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `num_items_t{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_keys.cu#L134)

<a id="api-80b070a801075"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `num_items_t{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_keys.cu#L218)

<a id="api-8fd1e1ab96c85"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `num_items_t{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L197)

<a id="api-3327e2bcc764e"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `num_items_t{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L241)

<a id="api-b6fc70a1fa5ca"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `val_t{0}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L211)

<a id="api-9806b40d376e2"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `value_t{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L198)

<a id="api-392875a1e3115"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `value_t{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L242)

<a id="api-aa86af4db2e41"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `values_in_it`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L214)

<a id="api-19315fbebe10b"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L660)

<a id="api-93ecac165c866"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L661)

<a id="api-34cb90b25563e"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L679)

<a id="api-1d3075ef7d317"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L680)

<a id="api-fab521d972ac8"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L660)

<a id="api-404cdfaf3416d"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L661)

<a id="api-c140095b9a7de"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L679)

<a id="api-dc667c84e2370"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L680)

<a id="api-e1d399763bf73"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L110)

<a id="api-0abab90893217"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L160)

<a id="api-c5e0e9ca9bfdd"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `int`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L110)

<a id="api-7ba41119c400a"></a> **`make_counting_iterator`**。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `int`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L160)

<a id="api-4cb1437d61ce3"></a> **`make_counting_iterator`**（`::TestForEachNSimpleAnySystem`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L157)

<a id="api-fc906149c4f38"></a> **`make_counting_iterator`**（`::TestForEachNSimpleAnySystem`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `5`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L161)

<a id="api-bbb480992a930"></a> **`make_counting_iterator`**（`::TestForEachSimpleAnySystem`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L142)

<a id="api-a92133203a913"></a> **`make_counting_iterator`**（`::TestForEachSimpleAnySystem`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `5`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L146)

<a id="api-0a44b34330b48"></a> **`make_counting_iterator`**（`::TestGatherCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `(int) output.size()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L346)

<a id="api-bd52013dca569"></a> **`make_counting_iterator`**（`::TestGatherCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `(int) source.size()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L337)

<a id="api-afd9294e4df06"></a> **`make_counting_iterator`**（`::TestGatherCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L330)

<a id="api-f233044f2cbdb"></a> **`make_counting_iterator`**（`::TestGatherCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L336)

<a id="api-a75c8472c25af"></a> **`make_counting_iterator`**（`::TestGatherCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L345)

<a id="api-67ac459c19f7e"></a> **`make_counting_iterator`**（`::TestGatherCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L347)

<a id="api-461d8cd929c0d"></a> **`make_counting_iterator`**（`::TestMergeByKeyFromCuDFDremel`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L305)

<a id="api-ce2fbf89b567d"></a> **`make_counting_iterator`**（`::TestMergeByKeyFromCuDFDremel`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `curr_rep_values_size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L306)

<a id="api-725b7993d398c"></a> **`make_counting_iterator`**（`::TestReduceCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L167)

<a id="api-93ea66d5e1234"></a> **`make_counting_iterator`**（`::TestReduceCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L168)

<a id="api-e54b4bef3f35e"></a> **`make_counting_iterator`**（`::TestReduceCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L167)

<a id="api-c648bf268467d"></a> **`make_counting_iterator`**（`::TestReduceCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L168)

<a id="api-a742bbfd27045"></a> **`make_counting_iterator`**（`::TestReduceIntoCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L192)

<a id="api-0e44ec3bf64d1"></a> **`make_counting_iterator`**（`::TestReduceIntoCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L193)

<a id="api-75ea312c30043"></a> **`make_counting_iterator`**（`::TestReduceIntoCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L192)

<a id="api-8bc8e5d378183"></a> **`make_counting_iterator`**（`::TestReduceIntoCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `T`；实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L193)

<a id="api-6bbd40ec8ab27"></a> **`make_counting_iterator`**（`::TestScatterCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L252)

<a id="api-c8087b7591000"></a> **`make_counting_iterator`**（`::TestScatterCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L258)

<a id="api-06b208989ca42"></a> **`make_counting_iterator`**（`::TestScatterCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L264)

<a id="api-f4ecac7b53fa7"></a> **`make_counting_iterator`**（`::TestScatterCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L266)

<a id="api-170c53c25bb3d"></a> **`make_counting_iterator`**（`::TestScatterCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `10`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L265)

<a id="api-14dfb5b62d002"></a> **`make_counting_iterator`**（`::TestScatterIfCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L289)

<a id="api-28cd87c3e3f44"></a> **`make_counting_iterator`**（`::TestScatterIfCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L295)

<a id="api-f65e2b1cb1b58"></a> **`make_counting_iterator`**（`::TestScatterIfCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L302)

<a id="api-82e07e4c0f4d7"></a> **`make_counting_iterator`**（`::TestScatterIfCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L304)

<a id="api-713d7c97133b0"></a> **`make_counting_iterator`**（`::TestScatterIfCountingIterator`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `10`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L303)

<a id="api-c4cef697e48f1"></a> **`make_counting_iterator`**（`::TestWrappedNamespace`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/namespace_wrapped.cu#L23)

<a id="api-0c531101739b3"></a> **`make_counting_iterator`**（`::TestWrappedNamespace`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。模板选择 `int`；实参 `1024`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/namespace_wrapped.cu#L23)

<a id="api-54be82dfa4b8a"></a> **`make_counting_iterator`**（`::generate_lhs_rhs`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `offset_t{0}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L111)

<a id="api-d7071ea6d2a6b"></a> **`make_counting_iterator`**（`::saxpy`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/range_view.cu#L163)

<a id="api-a69c5bb93d937"></a> **`make_counting_iterator`**（`::saxpy`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `size`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/range_view.cu#L164)

<a id="api-2a930deb3950f"></a> **`make_counting_iterator`**（`::verify_unique_indices`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `size_t{0}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L145)

<a id="api-2eb5fc8e5258f"></a> **`make_counting_iterator`**（`TestNestedZipFunction::operator()`）。按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组。实参 `0u`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L140)

<a id="api-001a013aaf170"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `counting_it`, `non_default_constructible_iterator_op{42}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_run_length_encode.cu#L295)

<a id="api-32e6afa650fc6"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::make_counting_iterator(num_items_t{0})`, `inc_t<key_t>{static_cast<cuda::std::size_t>(num_items)}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_keys.cu#L177)

<a id="api-2b54a0adbb7d8"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::make_counting_iterator(num_items_t{})`, `inc_t<key_t>{num_items}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L197)

<a id="api-d3ad764df6900"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::make_counting_iterator(num_items_t{})`, `inc_t<key_t>{num_items}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L241)

<a id="api-3aa7e762b7533"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::make_counting_iterator(num_items_t{})`, `inc_t<key_t>{static_cast<cuda::std::size_t>(num_items)}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_keys.cu#L133)

<a id="api-9fa4b45a59de5"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::make_zip_iterator(vec.begin(), cuda::counting_iterator{4})`, `fun`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_cuda_iterators.cu#L349)

<a id="api-1fe4d7e7e881f"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::make_zip_iterator(vec.begin(), cuda::counting_iterator{4})`, `fun`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_cuda_iterators.cu#L357)

<a id="api-18dedcbc53c79"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::make_zip_iterator(vec.begin(), cuda::counting_iterator{4})`, `fun`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_cuda_iterators.cu#L365)

<a id="api-9aa6810b8bf50"></a> **`make_transform_iterator`**。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `segment_index_it`, `index_to_offset_op`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_large_offsets.cu#L102)

<a id="api-98b672a3b03be"></a> **`make_transform_iterator`**（`::TestInclusiveScanByKeyTransformIterator`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `vals.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.inclusive.cu#L117)

<a id="api-004312ab2e1cb"></a> **`make_transform_iterator`**（`::TestMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L30)

<a id="api-9687410c1dc8b"></a> **`make_transform_iterator`**（`::TestMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L33)

<a id="api-7f6fa026bee43"></a> **`make_transform_iterator`**（`::TestMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.end()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L31)

<a id="api-8826ba978ef65"></a> **`make_transform_iterator`**（`::TestMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.end()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L34)

<a id="api-def820eaec5e2"></a> **`make_transform_iterator`**（`::TestMergeByKeyFromCuDFDremel`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `empties.begin()`, `offset_transformer`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L294)

<a id="api-561650a5b9591"></a> **`make_transform_iterator`**（`::TestMergeByKeyFromCuDFDremel`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `empties_idx.begin()`, `def_level_fn{}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L297)

<a id="api-6deebb4602b9e"></a> **`make_transform_iterator`**（`::TestMinElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L28)

<a id="api-cd92682be01ec"></a> **`make_transform_iterator`**（`::TestMinElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L31)

<a id="api-56d917e4053a5"></a> **`make_transform_iterator`**（`::TestMinElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.end()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L29)

<a id="api-c5c6c64a64408"></a> **`make_transform_iterator`**（`::TestMinElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.end()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L32)

<a id="api-0f0a2c8f7a641"></a> **`make_transform_iterator`**（`::TestMinMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/minmax_element.cu#L25)

<a id="api-fc206f6c58b6a"></a> **`make_transform_iterator`**（`::TestMinMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/minmax_element.cu#L29)

<a id="api-bf6133b8dd633"></a> **`make_transform_iterator`**（`::TestMinMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.end()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/minmax_element.cu#L26)

<a id="api-d03a6cc7e4305"></a> **`make_transform_iterator`**（`::TestMinMaxElementWithTransform`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `data.end()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/minmax_element.cu#L30)

<a id="api-0b6364d77c5f9"></a> **`make_transform_iterator`**（`::is_partitioned`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `first`, `::cuda::std::not_fn(pred)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/partition.inl#L191)

<a id="api-71d25e68e30ef"></a> **`make_transform_iterator`**（`::is_partitioned`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `last`, `::cuda::std::not_fn(pred)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/partition.inl#L192)

<a id="api-dfe6e21ffdd46"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `X.cbegin()`, `f1()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/range_view.cu#L194)

<a id="api-c755d9576ade8"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `count_begin`, `clamp<int>(lo, hi)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L106)

<a id="api-5a37901f320cb"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `count_end`, `clamp<int>(lo, hi)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L107)

<a id="api-5341cc258cb17"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cs_begin`, `cuda::std::negate<int>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L115)

<a id="api-465a7acb0c10c"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cs_end`, `cuda::std::negate<int>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L116)

<a id="api-b5fb936abaebb"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `cuda::counting_iterator(0)`, `[=] __host__ __device__(int flat)`, `{ int i = flat / cols; int j = flat % cols; return i + j * rows; }`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_columns.cu#L47)

<a id="api-8c7ba339d9239"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `flat_idx`, `[=] __host__ __device__(int flat)`, `{ return flat / cols; }`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_rows.cu#L40)

<a id="api-f592cfd35baad"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `flat_idx`, `[=] __host__ __device__(int flat)`, `{ return flat / rows; }`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_columns.cu#L40)

<a id="api-a52b1f85a7caf"></a> **`make_transform_iterator`**（`::main`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `values.begin()`, `clamp<int>(lo, hi)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L86)

<a id="api-e0b3a15b311ef"></a> **`make_transform_iterator`**（`::scan_horizontally`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `indices`, `row_index(n)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summed_area_table.cu#L68)

<a id="api-fd3f01f74e0f2"></a> **`make_transform_iterator`**（`::scan_horizontally`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `indices`, `row_index(n)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summed_area_table.cu#L69)

<a id="api-1c76164f96c1e"></a> **`make_transform_iterator`**（`::transpose`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `indices`, `transpose_index(n, m)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summed_area_table.cu#L55)

[返回cccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
