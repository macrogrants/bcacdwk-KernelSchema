# PORTABLE · 算法实参和分发对象（56）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-bdc2e3ce4a625c6"></a> `test_pairs`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `c2h::device_policy, keys2_d.begin(), keys2_d.end(), values2_d.begin(), key_to_value<Value>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L221)

<a id="operand-b0326bf9afcf08b"></a> `test_power_of_2`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `max_divisor, divisor_t{2}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/fast_modulo_division.pass.cpp#L22)

<a id="operand-516be614fbe50c0"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2(i, nt))), "int"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L80)

<a id="operand-c14d019a051784c"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2(hello, world))), "helloworld"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L85)

<a id="operand-007e0ca13e5311d"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2(hello , world))), "helloworld"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L90)

<a id="operand-4d24b6ee4c1f950"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2( hello, world))), "helloworld"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L95)

<a id="operand-539521972dd0a42"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2(hello,  world))), "helloworld"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L100)

<a id="operand-3c8d587e2d08807"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2(hello, world ))), "helloworld"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L105)

<a id="operand-45629589155d5a5"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2(hello, world ))), "helloworld"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L110)

<a id="operand-bae7f3676d326b9"></a> `test_pp_cat2`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_CAT2(-, >))), "->"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L121)

<a id="operand-7585a09ff498c44"></a> `test_pp_expand`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_EXPAND("hello world"))), "\"hello world\""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L170)

<a id="operand-a1647dad2129737"></a> `test_pp_expand`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_EXPAND('hello world'))), "'hello world'"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L175)

<a id="operand-4c540e606498027"></a> `test_pp_expand`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_EXPAND($%!&<->))), "$%!&<->"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L180)

<a id="operand-8eec82f450ecfc6"></a> `test_pp_expand`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_EXPAND($%!&""<->))), "$%!&\"\"<->"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L185)

<a id="operand-8c3b286ac91ecaf"></a> `test_pp_expand`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_EXPAND(THRUST_PP_EXPAND))), "THRUST_PP_EXPAND"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L190)

<a id="operand-9d68cce14a0d475"></a> `test_pp_expand`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_EXPAND( THRUST_PP_CAT2(THRUST_TEST_, PP_EXPAND_TARGET)() ))), "success"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L200)

<a id="operand-45064e29e528e5b"></a> `test_pp_stringize`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE("hello world")), "\"hello world\""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L46)

<a id="operand-e23a1fd1f9b5948"></a> `test_pp_stringize`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE('hello world')), "'hello world'"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L51)

<a id="operand-286d60734170518"></a> `test_pp_stringize`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE($%!&<->)), "$%!&<->"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L56)

<a id="operand-c374386b0a8ca02"></a> `test_pp_stringize`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE($%!&""<->)), "$%!&\"\"<->"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L61)

<a id="operand-d20c860033f25da"></a> `test_pp_stringize`。用测试框架比较两个值相等。实参 `std::string(THRUST_PP_STRINGIZE(THRUST_PP_STRINGIZE)), "THRUST_PP_STRINGIZE"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L66)

<a id="operand-0af8f763858a351"></a> `test_qk_rmsnorm_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y_flat[r:r + 1], ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L709)

<a id="operand-6990dc51364dade"></a> `test_qknorm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y_ref, y, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L187)

<a id="operand-db10de7c079cc9c"></a> `test_qknorm_int64_stride`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y, y_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L405)

<a id="operand-b3a9af070005a0f"></a> `test_ready`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "Should not have thrown"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.ready.pass.cpp#L29)

<a id="operand-b1ce1c5e56a3c9e"></a> `test_rmsnorm_int64_stride`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y, y_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L386)

<a id="operand-2a046194706edd1"></a> `test_rmsnorm_quant_int64_stride`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y.float(), y_ref.float(), rtol=1, atol=1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L423)

<a id="operand-78929a315405783"></a> `test_segmented_reduce_transform_output_iterator`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `d_output.get(), expected.get(), atol=1e-06`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L303)

<a id="operand-1b210ee5beae687"></a> `test_single_decode_mask`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o, o_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L79)

<a id="operand-ca5a578ba35b1ad"></a> `test_single_decode_tensor_cores`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o, o_tensor_cores, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L98)

<a id="operand-ea2ffb4aa41e5e2"></a> `test_single_prefill_with_kv_cache`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o, o_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L187)

<a id="operand-4f2e1604ad2bd1d"></a> `test_single_prefill_with_kv_cache`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `lse, lse_ref.squeeze(0), rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L188)

<a id="operand-08f02a3b19ebdf2"></a> `test_smem_roundtrip_complex64`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, x, atol=1e-06, rtol=1e-06`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L181)

<a id="operand-da018e3133c4792"></a> `test_sync`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "Should not have thrown"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.sync.pass.cpp#L38)

<a id="operand-0c2418f43b7d16d"></a> `test_trace_default_check`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 2.0, 3.0], dtype=torch.float32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L51)

<a id="operand-c3d39d463039181"></a> `test_trace_default_check`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1, 2, 3], dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L66)

<a id="operand-6d1b7b7e9940533"></a> `test_trace_default_check`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1, 2, 0], dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L67)

<a id="operand-cd8a9c9bde7e684"></a> `test_transform_api`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_api.cu#L50)

<a id="operand-89871d00f919eb6"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0, 2, 5], dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L659)

<a id="operand-0c27e321576cdc5"></a> `test_varlen_against_fla`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `our_h.float(), ref_h.float(), atol=0.01, rtol=0.01, msg=f'varlen h_out mismatch seqs={seq_lens} H={H} gk={use_gk} h0={use_h0}'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L251)

<a id="operand-adc2daca7c5f084"></a> `test_varlen_against_fla`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `our_vnew.float(), ref_vnew.float(), atol=0.01, rtol=0.01, msg=f'varlen v_new mismatch seqs={seq_lens} H={H} gk={use_gk} h0={use_h0}'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L259)

<a id="operand-7163c9ccbd5d830"></a> `test_varlen_against_fla`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `our_ht.float(), ref_ht.float(), atol=0.01, rtol=0.01, msg=f'varlen ht mismatch seqs={seq_lens} H={H} gk={use_gk} h0={use_h0}'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L267)

<a id="operand-ee664938ed1a206"></a> `test_varlen_namedtuple_tvm_ffi`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, cu_seqlens`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_namedtuple_tvm_ffi.py#L60)

<a id="operand-1111675e0b6575c"></a> `test_varlen_vs_nonvarlen`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `h_nv.float(), h_vl.float(), atol=1e-06, rtol=1e-06, msg='varlen vs non-varlen h_out mismatch for single sequence'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L293)

<a id="operand-4f4c0899b15517b"></a> `test_varlen_vs_nonvarlen`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `vnew_nv.float(), vnew_vl.float(), atol=1e-06, rtol=1e-06, msg='varlen vs non-varlen v_new mismatch for single sequence'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L300)

<a id="operand-54019257f43d93f"></a> `test_vectorized`。按原输入范围次序搬到目标起点。实参 `c2h::device_policy, target_values_d.begin(), target_values_d.end(), values_d.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_binary_search.cu#L45)

<a id="operand-270c085b6498f75"></a> `test_vectorized`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `c2h::device_policy, values_d.begin(), values_d.end(), compare_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_binary_search.cu#L46)

<a id="operand-1d6fc8e3bb514e1"></a> `test_vnew_no_gating`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `our_vnew.float(), ref_vnew.float(), atol=0.01, rtol=0.01, msg=f'v_new no-gating mismatch B={B} T={T} H={H}'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L165)

<a id="operand-89d7be6b6432ddf"></a> `test_wait`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "Should not have thrown"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.wait.pass.cpp#L40)









<a id="operand-1ed395204c6c5f6"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L67)

<a id="operand-98cdc992dee6a18"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add.pass.cpp#L76)

<a id="operand-13388c74c45b3ce"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L67)

<a id="operand-d2d5c9dc9a41889"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_add_explicit.pass.cpp#L76)

<a id="operand-6e139b340f4ca20"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L67)

<a id="operand-d080bdef7bf1343"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L76)

<a id="operand-f7a410b359810ba"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L68)

<a id="operand-b1fd2a152271691"></a> `testp`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L77)

<a id="operand-90165eb66ed0f39"></a> `throwMyAnyExpression`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "Exceptions are disabled"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/any_helpers.h#L297)

<a id="operand-644e771ed40b968"></a> `throwMyAnyExpression`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "Exceptions are disabled"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/experimental_any_helpers.h#L245)

<a id="operand-b7cc1d1600da286"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L16)

<a id="operand-5270ce5ebebc0a8"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L27)

<a id="operand-daa93305e39f295"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L37)

<a id="operand-7e17ed52749d46d"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L47)

<a id="operand-7fdfd8b1f6ba5c2"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L57)

<a id="operand-b43e9d0b5fcd281"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L66)

<a id="operand-a65aa6568069a80"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L75)

<a id="operand-98708e0a2bb8d01"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L84)

<a id="operand-1f122b71e2cc9d4"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L93)

<a id="operand-19e37f7e281c04d"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L102)

<a id="operand-fc37f6d76ef3fb1"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L111)

<a id="operand-735d575e6520478"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L120)

<a id="operand-952497d536b16b1"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L129)

<a id="operand-27564fc0cc05987"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L138)

<a id="operand-359fa3090b281c4"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L147)

<a id="operand-c84d5a094a8cf10"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L156)

<a id="operand-015499c7adafeb3"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L165)

<a id="operand-6f7f2f3e9e84aac"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L174)

<a id="operand-99ea22c14812d11"></a> `thrust::complex<T> operator()`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/complex_transform.cu#L183)

<a id="operand-e97f4850aed0e4d"></a> `thrust::complex<T> proj`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cproj.h#L45)

<a id="operand-c41ace6365dba7a"></a> `thrust::complex<double> ccos`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L186)

<a id="operand-5bb93e1d4ec142f"></a> `thrust::complex<double> ccos`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `-z.imag(), z.real()`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L189)

<a id="operand-2e96729ed67644c"></a> `thrust::complex<double> ccos`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L189)

<a id="operand-853cfc4700de99d"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L62)

<a id="operand-c74759e2719b3ea"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::cosh(x), x * y`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L82)

<a id="operand-9d6b059c8db7f84"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L82)

<a id="operand-d0bc16f551fef84"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::cosh(x) * ::cuda::std::cos(y), ::cuda::std::sinh(x) * ::cuda::std::sin(y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L86)

<a id="operand-c2b14245a89b77e"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L86)

<a id="operand-485f35085a0ea67"></a> `thrust::complex<double> ccosh`。计算自然指数。实参 `::cuda::std::fabs(x)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L94)

<a id="operand-e552c8959580db5"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L95)

<a id="operand-3869f596380789b"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `h * ::cuda::std::cos(y), ::cuda::std::copysign(h, x) * ::cuda::std::sin(y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L95)

<a id="operand-1cd4abe2ccd9a0c"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::fabs(x), y`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L100)

<a id="operand-a404750d3b34415"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L100)

<a id="operand-9e3eba2ecc31e11"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L108)

<a id="operand-de08d4c764fa488"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `h * h * ::cuda::std::cos(y), h * ::cuda::std::sin(y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L108)

<a id="operand-129af8d4779b2ae"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L123)

<a id="operand-3192e50da312f78"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `y - y, ::cuda::std::copysign(0.0, x * (y - y))`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L123)

<a id="operand-4ad01bcd8594264"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L136)

<a id="operand-2fad3655dd24d49"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `x * x, ::cuda::std::copysign(0.0, x) * y`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L136)

<a id="operand-7bb94eccb4a5716"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L138)

<a id="operand-afd06914f42f358"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `x * x, ::cuda::std::copysign(0.0, (x + x) * y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L138)

<a id="operand-8da7e4c9519e5ce"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L151)

<a id="operand-092dfd9376e6ee0"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `y - y, x * (y - y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L151)

<a id="operand-daae3d207654328"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L167)

<a id="operand-0814329d1029a16"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `x * x, x * (y - y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L167)

<a id="operand-da3e385384b020e"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `(x * x) * ::cuda::std::cos(y), x * ::cuda::std::sin(y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L169)

<a id="operand-1068b65c2a9405b"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L169)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
