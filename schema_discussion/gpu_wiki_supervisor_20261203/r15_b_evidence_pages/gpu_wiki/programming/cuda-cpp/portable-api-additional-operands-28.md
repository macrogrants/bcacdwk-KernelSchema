# PORTABLE · 算法实参和分发对象（28）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-b6f913456a0fc9c"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。在断言启用情况下检查传入布尔条件。实参 `__arrive_count_update <= (1 << 20) - 1, "Arrival count update cannot exceed 2^20 - 1."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L50)

<a id="operand-39c6c1ae8f097c1"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。在断言启用情况下检查传入布尔条件。实参 `__transaction_count_update >= 0, "Transaction count update must be non-negative."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L51)

<a id="operand-0b9dc3450be076a"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。在断言启用情况下检查传入布尔条件。实参 `__transaction_count_update <= (1 << 20) - 1, "Transaction count update cannot exceed 2^20 - 1."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L53)

<a id="operand-6feca6079002cb2"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L55)

<a id="operand-086304010978f51"></a> `barrier<thread_scope_block>::arrival_token barrier_arrive_tx`。对当前 phase 提交一次到达。实参 `::cuda::ptx::sem_release, ::cuda::ptx::scope_cta, ::cuda::ptx::space_shared, __native_handle, __arrive_count_update`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_arrive_tx.h#L83)

<a id="operand-acc63520a245388"></a> `barrier_expect_tx`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_expect_tx.h#L41)

<a id="operand-0310cb6fcd0445c"></a> `barrier_expect_tx`。在断言启用情况下检查传入布尔条件。实参 `::cuda::device::is_address_from(::cuda::device::barrier_native_handle(__b), ::cuda::device::address_space::shared), "Barrier must be located in local shared memory."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_expect_tx.h#L43)

<a id="operand-6f17796955d980c"></a> `barrier_expect_tx`。在断言启用情况下检查传入布尔条件。实参 `__transaction_count_update >= 0, "Transaction count update must be non-negative."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_expect_tx.h#L46)

<a id="operand-71402b1a92987c4"></a> `barrier_expect_tx`。在断言启用情况下检查传入布尔条件。实参 `__transaction_count_update <= (1 << 20) - 1, "Transaction count update cannot exceed 2^20 - 1."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_expect_tx.h#L48)

<a id="operand-f57b02689043ed2"></a> `basic`。计算与给定值相等的元素数。实参 `policy.with_stream(launch.get_stream().get_stream()), in.begin(), in.end(), T{42}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count/basic.cu#L34)

<a id="operand-d86fe3652aeb7cd"></a> `basic`。统计满足谓词的输入数。实参 `policy.with_stream(launch.get_stream().get_stream()), in.begin(), in.end(), equal_to_42{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count_if/basic.cu#L43)

<a id="operand-04dd08f56ecd352"></a> `basic`。把给定操作应用到范围内每个输入。实参 `policy.with_stream(launch.get_stream().get_stream()), in.begin(), in.end(), op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each/basic.cu#L46)

<a id="operand-ee97dfae835b9ad"></a> `basic`。按给定生成器填入输出范围。实参 `policy.with_stream(launch.get_stream().get_stream()), output.begin(), output.end(), generator<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/generate/basic.cu#L36)

<a id="operand-d01d6add2c2273e"></a> `basic`。以当前初始值和运算归约输入范围。实参 `policy.with_stream(launch.get_stream().get_stream()), in.begin(), in.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/reduce/basic.cu#L34)

<a id="operand-f04c59da4dd4f38"></a> `basic`。计算相邻输入的差。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/basic.cu#L24)

<a id="operand-c7b053b68d212c6"></a> `basic`。计算相邻输入的差。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin(), custom_op<T>{42}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/custom.cu#L42)

<a id="operand-7e6113cec2ebdad"></a> `basic`。计算相邻输入的差。实参 `policy(alloc, launch), vec.begin(), vec.end(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/adjacent_difference/in_place.cu#L24)

<a id="operand-d77b4f69148107d"></a> `basic`。统计满足谓词的输入数。实参 `input.cbegin(), input.cend(), select_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L23)

<a id="operand-fedf756ba09d6dc"></a> `basic`。只将满足谓词的元素转入输出范围。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin(), select_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L33)

<a id="operand-5d99ab50c33c092"></a> `basic`。用给定值填充整个目标范围。实参 `policy(alloc, launch), output.begin(), output.end(), T{42}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/fill/basic.cu#L23)

<a id="operand-93d2d5a11326d18"></a> `basic`。把给定操作应用到范围内每个输入。实参 `policy(alloc, launch), in.begin(), in.end(), op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/for_each/basic.cu#L34)

<a id="operand-c4ac012af02cba1"></a> `basic`。按给定生成器填入输出范围。实参 `policy(alloc, launch), output.begin(), output.end(), generator<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/generate/basic.cu#L32)

<a id="operand-b5a350d6ea6f54d"></a> `basic`。按所选算术组成内积。实参 `policy(alloc, launch), lhs.begin(), lhs.end(), rhs.begin(), T{0}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/inner_product/basic.cu#L26)

<a id="operand-b91225b701a8b34"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `in.begin(), in.begin() + elements_in_lhs`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L21)

<a id="operand-cfcbc2a89ea1abd"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `in.begin() + elements_in_lhs, in.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L22)

<a id="operand-3bd989496d184d1"></a> `basic`。合并两段已排序范围。实参 `policy(alloc, launch), in.cbegin(), in.cbegin() + elements_in_lhs, in.cbegin() + elements_in_lhs, in.cend(), out.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L31)

<a id="operand-49ab432b8d8ef34"></a> `basic`。以当前初始值和运算归约输入范围。实参 `policy(alloc, launch), in.begin(), in.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/basic.cu#L23)

<a id="operand-44fb40b43d8afc7"></a> `basic`。将相邻相等的元素压缩成一项。实参 `out_keys.begin(), out_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L24)

<a id="operand-47f5fd11af84775"></a> `basic`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `policy(alloc, launch), in_keys.begin(), in_keys.end(), in_vals.begin(), out_keys.begin(), out_vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/by_key.cu#L38)

<a id="operand-71c9996ecd926c1"></a> `basic`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin(), T{}, max_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/max.cu#L25)

<a id="operand-e2b36bd6b275de1"></a> `basic`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/exclusive/sum.cu#L25)

<a id="operand-bef0386a5698af0"></a> `basic`。做包含当前位置元素的前缀扫描。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin(), max_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/max.cu#L25)

<a id="operand-f056864471fd10d"></a> `basic`。做包含当前位置元素的前缀扫描。实参 `policy(alloc, launch), input.cbegin(), input.cend(), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/sum.cu#L25)

<a id="operand-6efd857b1c09aec"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `input.begin(), input.begin() + elements_in_A`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/base.cuh#L25)

<a id="operand-2f265465d1b56dc"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `input.begin() + elements_in_A, input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/base.cuh#L26)

<a id="operand-e9cb6b54a3b2143"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `in_keys.begin(), in_keys.begin() + elements_in_A`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/by_key.cuh#L28)

<a id="operand-e6eafa36a334322"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `in_keys.begin() + elements_in_A, in_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/by_key.cuh#L29)

<a id="operand-5c8fe421d229e30"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `policy(alloc, launch), vec.begin(), vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys.cu#L29)

<a id="operand-652cb5a052ae0c9"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `policy(alloc, launch), vec.begin(), vec.end(), less_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys_custom.cu#L29)

<a id="operand-ce1ebf7e7d5d7f5"></a> `basic`。按 key 重排并同步移动配对 value。实参 `policy(alloc, launch), keys.begin(), keys.end(), vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L33)

<a id="operand-07a4a4b6a908422"></a> `basic`。按 key 重排并同步移动配对 value。实参 `policy(alloc, launch), keys.begin(), keys.end(), vals.begin(), less_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs_custom.cu#L34)

<a id="operand-b3e48278358abd2"></a> `basic`。先映射各输入，再用指定初值与二元运算归约。实参 `policy(alloc, launch), in.begin(), in.end(), square_t<T>{}, T{}, ::cuda::std::plus<T>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform_reduce/sum.cu#L33)

<a id="operand-1c3fcb3dd8cc7d9"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `data.begin(), data.begin() + elements`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/base.cu#L20)

<a id="operand-e3ad355b58e2f3c"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `data.begin(), data.begin() + elements`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L20)

<a id="operand-51813de51c3a217"></a> `basic`。定位首个不小于目标值的元素。实参 `policy(alloc, launch), data.begin(), data.begin() + elements, data.begin() + elements, data.end(), result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L27)

<a id="operand-4845776486494f3"></a> `basic`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `data.begin(), data.begin() + elements`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/upper_bound.cu#L20)

<a id="operand-02859ec2e92880a"></a> `basic`。定位首个大于目标值的元素。实参 `policy(alloc, launch), data.begin(), data.begin() + elements, data.begin() + elements, data.end(), result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/upper_bound.cu#L27)

<a id="operand-9e2e80ec1cf9e13"></a> `bench_fi`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0] + list(endpoints), dtype=torch.int64, device=device`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_prefill.py#L99)

<a id="operand-dc22faefdfde641"></a> `bench_fla`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0] + list(endpoints), dtype=torch.int32, device=device`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_prefill.py#L155)

<a id="operand-67ccf934ea9b52d"></a> `benchmark`。用给定值填充整个目标范围。实参 `policy(alloc), b.begin() + same_elements, b.end(), T{2}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L20)

<a id="operand-87e53b45181082f"></a> `benchmark`。按元素比较给定的两个范围。实参 `policy(alloc, launch), a.begin(), a.end(), b.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L29)

<a id="operand-f6c49f1ca77b77c"></a> `benchmark_chunk_intra_uniform`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `exclusive_cumsum(seq_lens), dtype=torch.int32, device=device`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_chunk_intra.py#L86)

<a id="operand-facedca5fc4bdf8"></a> `benchmark_chunk_intra_varlen`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `exclusive_cumsum(seq_lens), dtype=torch.int32, device=device`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_chunk_intra.py#L152)

<a id="operand-a685804616be37d"></a> `benchmark_impl`。按需对被解引用的底层值应用 unary 函子。实参 `impl::embed_op<value_t>, input_raw_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/running-min-max.cu#L214)

<a id="operand-9da363a6c583d87"></a> `benchmark_recompute_wu_uniform`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `exclusive_cumsum(seq_lens), dtype=torch.int32, device=device`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_recompute_wu.py#L145)

<a id="operand-3d1cca7f5050c74"></a> `benchmark_recompute_wu_varlen`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `exclusive_cumsum(seq_lens), dtype=torch.int32, device=device`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_recompute_wu.py#L214)

<a id="operand-2bef18b7bfdf850"></a> `binary_search`。定位首个不小于目标值的元素。实参 `first, last, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scalar/binary_search.inl#L101)

<a id="operand-89cbee9dfcb7429"></a> `bitmask`。在断言启用情况下检查传入布尔条件。实参 `__width >= 0 && __width <= __digits, "width out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitmask.h#L72)

<a id="operand-b2002691af567bf"></a> `bitmask`。在断言启用情况下检查传入布尔条件。实参 `__start >= 0 && __start <= __digits, "start position out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitmask.h#L73)

<a id="operand-934315d08267a2d"></a> `bitmask`。在断言启用情况下检查传入布尔条件。实参 `__start + __width <= __digits, "start position + width out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitmask.h#L74)

<a id="operand-4e30663a894fcf6"></a> `block_stream`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/host_launch.cu#L18)

<a id="operand-f13295238118abf"></a> `bmm_fp8`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `A`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L25)

<a id="operand-26b00fc2474cefe"></a> `bmm_fp8`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `B`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L26)

<a id="operand-77455d3dec1af9e"></a> `bmm_fp8`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `D`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L27)

<a id="operand-17f8fca65fa8d3f"></a> `bmm_fp8_get_algos`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `A`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L69)

<a id="operand-060825a44721771"></a> `bmm_fp8_get_algos`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `B`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L70)

<a id="operand-502c22adb665c6b"></a> `bmm_fp8_get_algos`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `D`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L71)

<a id="operand-7ffac9b9dcfb24c"></a> `bmm_fp8_run_with_algo`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `A`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L110)

<a id="operand-4920c4d327e601c"></a> `bmm_fp8_run_with_algo`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `B`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L111)

<a id="operand-e29a09f21fd2c23"></a> `bmm_fp8_run_with_algo`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `D`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bmm_fp8.cu#L112)

<a id="operand-1d4eab21f22d255"></a> `bootstrapCreateRoot`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&listenSock, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L407)

<a id="operand-2d5085538c4ab63"></a> `bootstrapCreateRoot`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&args, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L412)

<a id="operand-29b59d31cb6516f"></a> `bootstrapInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L689)

<a id="operand-cabff237896152c"></a> `bootstrapInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state->peerProxyAddresses, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L807)

<a id="operand-c3d057df9f5f378"></a> `bootstrapInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&proxySocket, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L808)

<a id="operand-eaac7a00934c181"></a> `bootstrapInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state->peerProxyAddressesUDS, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L811)

<a id="operand-2928d854fef9a62"></a> `bootstrapInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state->peerP2pAddresses, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L817)

<a id="operand-d59d393d3114465"></a> `bootstrapInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&rasRanks, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L823)

<a id="operand-a93bb2446dc9a9f"></a> `bootstrapRoot(void* rargs)`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&rankInfo, nrecv`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L329)

<a id="operand-72ea0d4ee0509a8"></a> `bootstrapRoot(void* rargs)`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&rankAddressesRoot, nrecv`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L330)

<a id="operand-28b1ab54f578aa8"></a> `bootstrapSplit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L876)

<a id="operand-e3fa3f28ac5ff19"></a> `bootstrapSplit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state->peerP2pAddresses, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L918)

<a id="operand-ffb4a82400c4e72"></a> `bootstrapSplit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state->peerProxyAddresses, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L927)

<a id="operand-70f6cafe233da07"></a> `bootstrapSplit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&state->peerProxyAddressesUDS, nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L928)

<a id="operand-f2d0797d2b3a9e9"></a> `bootstrapSplit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&proxySocket, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L930)

<a id="operand-f1834771f661f73"></a> `bulk_can_be_used_with_a_function`。从目标起点填充指定数量。实参 `counter1, n, 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_bulk.cu#L267)

<a id="operand-2725ddf91610b30"></a> `bulk_chunked_can_be_used_with_a_function`。从目标起点填充指定数量。实参 `counter2, n, 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_bulk.cu#L284)

<a id="operand-2b4518fe6d1b64a"></a> `bulk_unchunked_can_be_used_with_a_function`。从目标起点填充指定数量。实参 `counter3, n, 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_bulk.cu#L301)

<a id="operand-4771e92a602e1f2"></a> `call_merge`。合并两段已排序范围。实参 `std::forward<Args>(args)...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L9)

<a id="operand-c4128d2729d6255"></a> `call_merge`。合并两段已排序范围。实参 `std::forward<Args>(args)...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L13)

<a id="operand-a74fcc5bfeb896f"></a> `call_merge`。合并两段已排序范围。实参 `std::forward<Args>(args)..., C{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L19)

<a id="operand-d767524d0c38279"></a> `cas_device_relaxed_non_volatile`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/atomic_codegen/atomic_cas_non_volatile.cu#L5)

<a id="operand-b2a810b153f0402"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1949)

<a id="operand-f96e0b60fed0e96"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1949)

<a id="operand-47325b6a4d0ab57"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1956)

<a id="operand-148c2441fc973a5"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1956)

<a id="operand-c3868423f5b3cb8"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bytes.data()`。 模板 `float>*`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1963)

<a id="operand-ab0c4223c41a57a"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1963)

<a id="operand-ac999c3115330ab"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bytes.data()`。 模板 `tfloat32_t>*`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1968)

<a id="operand-93032b8d71a2538"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1968)

<a id="operand-3e3780455cda9ba"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bytes.data()`。 模板 `double>*`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1973)

<a id="operand-e323297474f5560"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/util.cu#L1973)

<a id="operand-f8fb39025351bc6"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1948)

<a id="operand-29c4c55132ebc83"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1948)

<a id="operand-bb88f0b2a0da9b9"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1955)

<a id="operand-b6a8dafc35d05ad"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::bfloat16_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1955)

<a id="operand-e6f516ac2b07b6a"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bytes.data()`。 模板 `float>*`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1962)

<a id="operand-8c5d692422fa4d8"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1962)

<a id="operand-84961eca85ef1bb"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `bytes.data()`。 模板 `tfloat32_t>*`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1967)

<a id="operand-193c6e771864d68"></a> `cast_from_double`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `tfloat32_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/util.cu#L1967)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
