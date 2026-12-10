# PORTABLE · 参考实例与测试条件（9）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e92b52cf2852478"></a> `test_mla_paged_fi_trace`。测试断言要求 `axes['head_dim_kpe']['value']` 等于 `head_dim_kpe`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L392)

<a id="operand-92fb5f7a2020265"></a> `test_mla_paged_fi_trace`。测试断言要求 `axes['page_size']['value']` 等于 `page_size`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L393)

<a id="operand-aefdbd6ffc37e94"></a> `test_mm_bf16_fi_trace`。测试断言要求 `defn['axes']['N']['value']` 等于 `4096`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L282)

<a id="operand-7ad95eb159c4754"></a> `test_mm_bf16_fi_trace`。测试断言要求 `defn['axes']['K']['value']` 等于 `4096`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L283)

<a id="operand-264638d7e7a81d4"></a> `test_mm_bf16_fi_trace`。测试断言要求 `defn['axes']['M']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L284)

<a id="operand-b2eeb460a1f31e6"></a> `test_mm_bf16_fi_trace`。测试断言要求 `defn['inputs']['A']['shape']` 等于 `['M', 'K']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L285)

<a id="operand-65d11795123c445"></a> `test_mm_bf16_fi_trace`。测试断言要求 `defn['inputs']['B']['shape']` 等于 `['K', 'N']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L286)

<a id="operand-d37d24e2ffe72dc"></a> `test_mm_bf16_fi_trace`。测试断言要求 `defn['outputs']['C']['shape']` 等于 `['M', 'N']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L287)

<a id="operand-c2b97170560c534"></a> `test_module_status_cmd_with_filters`。测试断言要求 `'=== Summary ==='` 属于 `out`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds_gpu.py#L113)

<a id="operand-1e58b4f3911077c"></a> `test_module_status_cmd_with_filters`。测试断言要求 `'=== Summary ==='` 属于 `out`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds_gpu.py#L117)

<a id="operand-d295db427d8c4e2"></a> `test_module_status_cmd_with_filters`。测试断言要求 `'=== Summary ==='` 属于 `out`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds_gpu.py#L121)

<a id="operand-56224b186f5e912"></a> `test_nested_struct_in_zip_iterator`。测试断言要求 `result['position']['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L139)

<a id="operand-9e111f883bc3042"></a> `test_nested_struct_in_zip_iterator`。测试断言要求 `result['position']['y']` 等于 `expected_y`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L140)

<a id="operand-ce85a74d5323d4a"></a> `test_nested_struct_in_zip_iterator`。测试断言要求 `result['color']['r']` 等于 `expected_r`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L141)

<a id="operand-f731992442cfe3f"></a> `test_nested_struct_in_zip_iterator`。测试断言要求 `result['color']['g']` 等于 `expected_g`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L142)

<a id="operand-3f28c564d99fb31"></a> `test_nested_struct_in_zip_iterator`。测试断言要求 `result['color']['b']` 等于 `expected_b`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L143)

<a id="operand-94f5bc76eba1ed0"></a> `test_nested_struct_inline`。测试断言要求 `result['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L90)

<a id="operand-0112242af2d515d"></a> `test_nested_struct_inline`。测试断言要求 `result['inner']['a']` 等于 `expected_a`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L91)

<a id="operand-d4855d14d7b2f58"></a> `test_nested_struct_inline`。测试断言要求 `np.isclose(result['inner']['b'], expected_b)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L92)

<a id="operand-ce318b7964ae3df"></a> `test_nested_struct_tuple_construction`。测试断言要求 `result['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L282)

<a id="operand-b14d87bcd50e679"></a> `test_nested_struct_tuple_construction`。测试断言要求 `result['inner']['a']` 等于 `expected_a`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L283)

<a id="operand-9bfc3becb301e00"></a> `test_nested_struct_tuple_construction`。测试断言要求 `np.isclose(result['inner']['b'], expected_b)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L284)

<a id="operand-3fae4cc4677b254"></a> `test_no_warn_on_hopper`。测试断言要求 `_make(buf, 'auto')` 等于 `[]`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_auto_backend_warning.py#L56)

<a id="operand-d954530fe8223ed"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 `rmsnorm_trace.check([ref], [ref + 0.0005])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L109)

<a id="operand-1f1e51a2362f887"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`rmsnorm_trace.check([ref], [ref + 0.005])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L110)

<a id="operand-51be24717bfce2e"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 `layernorm_trace.check([ref], [ref + 0.005])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L112)

<a id="operand-fe328b65d7f6be2"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`layernorm_trace.check([ref], [ref + 0.05])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L113)

<a id="operand-c3d2144e4427bb7"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 `rmsnorm_quant_trace.check([ref], [ref + 0.5])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L115)

<a id="operand-f30e51c001a6412"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`rmsnorm_quant_trace.check([ref], [ref + 4.0])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L116)

<a id="operand-f65bcd9993e5241"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 `fused_add_rmsnorm_quant_trace.check([ref, residual], [ref + 0.5, residual + 0.0005])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L119)

<a id="operand-b7a7dd92fb83ecb"></a> `test_norm_trace_check_tolerances_match_unit_tests`。测试断言要求 以下条件不成立（`fused_add_rmsnorm_quant_trace.check([ref, residual], [ref + 0.5, residual + 0.005])`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L123)

<a id="operand-ec8d50ba91e882a"></a> `test_nvshmem`。测试断言要求 `uid` 对象不同于 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_nvshmem.py#L17)

<a id="operand-fe58343da991292"></a> `test_nvshmem_1_gpu`。测试断言要求 `fi_nvshmem.my_pe()` 等于 `0`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_nvshmem.py#L7)

<a id="operand-c6496db42d23e54"></a> `test_nvshmem_1_gpu`。测试断言要求 `fi_nvshmem.n_pes()` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_nvshmem.py#L8)

<a id="operand-7b37789afe7281e"></a> `test_permutation_iterator_advance`。测试断言要求 `d_output[0].get()` 等于 `expected`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L222)

<a id="operand-5fbe29fafd00ba6"></a> `test_permutation_iterator_equality`。测试断言要求 `it1.kind` 等于 `it2.kind` 等于 `it3.kind`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L29)

<a id="operand-4c36071361b9687"></a> `test_permutation_iterator_equality`。测试断言要求 `it1.kind` 不等于 `it4.kind`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L33)

<a id="operand-5ac7d49f6986cd9"></a> `test_permutation_iterator_equality`。测试断言要求 `it1.kind` 不等于 `it5.kind`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L37)

<a id="operand-b00b9a48df9e296"></a> `test_permutation_iterator_of_zip_iterator`。测试断言要求 `result['value_0']` 等于 `d_values1[indices].sum()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L90)

<a id="operand-47343ebf8c967df"></a> `test_permutation_iterator_of_zip_iterator`。测试断言要求 `result['value_1']` 等于 `d_values2[indices].sum()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L91)

<a id="operand-e380b77d452865b"></a> `test_permutation_iterator_with_array_values`。测试断言要求 `d_output[0]` 等于 `values[indices].sum()`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L50)

<a id="operand-782c577a7dd2803"></a> `test_permutation_iterator_with_iterator_values`。测试断言要求 `d_output[0]` 等于 `expected`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L66)

<a id="operand-f13aa26f3c87ac0"></a> `test_reduce_nested_struct_direct`。测试断言要求 `result['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L46)

<a id="operand-5a4627c0badf4bd"></a> `test_reduce_nested_struct_direct`。测试断言要求 `result['inner']['a']` 等于 `expected_a`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L47)

<a id="operand-8df41c568131775"></a> `test_reduce_nested_struct_direct`。测试断言要求 `np.isclose(result['inner']['b'], expected_b)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L48)

<a id="operand-2a3804965ddb56f"></a> `test_rmsnorm_fi_trace`。测试断言要求 `axes['batch_size']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L181)

<a id="operand-715c5fe5ab590ab"></a> `test_rmsnorm_fi_trace`。测试断言要求 `axes['hidden_size']['type']` 等于 `'const'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L182)

<a id="operand-2aa0bc019259b3d"></a> `test_rmsnorm_fi_trace`。测试断言要求 `axes['hidden_size']['value']` 等于 `4096`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L183)

<a id="operand-c60456463b5922d"></a> `test_rmsnorm_fi_trace`。测试断言要求 `defn['inputs']['hidden_states']['shape']` 等于 `['batch_size', 'hidden_size']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L185)

<a id="operand-59b05eaa2aecfed"></a> `test_rmsnorm_fi_trace`。测试断言要求 `defn['inputs']['weight']['shape']` 等于 `['hidden_size']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L186)

<a id="operand-10d46f31faccd74"></a> `test_rmsnorm_fi_trace`。测试断言要求 `defn['outputs']['output']['shape']` 等于 `['batch_size', 'hidden_size']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L187)

<a id="operand-5261a4b0e390355"></a> `test_rmsnorm_fi_trace`。测试断言要求 `defn['outputs']['output']['dtype']` 等于 `'bfloat16'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L188)

<a id="operand-58c20a65c555d46"></a> `test_rmsnorm_fi_trace`。测试断言要求 `'check'` 属于 `defn`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L189)

<a id="operand-f84ec79f6ce023d"></a> `test_rmsnorm_fi_trace`。测试断言要求 `'def _norm_check'` 属于 `defn['check']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L190)

<a id="operand-eef961870c4a2bf"></a> `test_rmsnorm_fi_trace_via_helper`。测试断言要求 `defn['axes']['hidden_size']['value']` 等于 `7168`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L201)

<a id="operand-0f02ef1a7a7d77c"></a> `test_sanity_check_urllib_behavior`。测试断言要求 `joined` 等于 `'https://example.com/some/path/file.txt'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L23)

<a id="operand-fdbfd69e29ccfa8"></a> `test_sanity_check_urllib_behavior`。测试断言要求 `joined` 等于 `'https://example.com/some/path/file.txt'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L27)

<a id="operand-eca0552e0c3ce47"></a> `test_sanity_check_urllib_behavior`。测试断言要求 `joined` 等于 `'https://example.com/file.txt'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L30)

<a id="operand-182c0f3933c7e15"></a> `test_sanity_check_urllib_behavior`。测试断言要求 `joined` 等于 `'https://example.com/file.txt'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L35)

<a id="operand-89de9f264b48995"></a> `test_sanity_check_urllib_behavior`。测试断言要求 `joined` 等于 `'https://example.com/some/path/more/path/file.txt'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L38)

<a id="operand-fa61c68da10f874"></a> `test_sanity_check_urllib_behavior`。测试断言要求 `joined` 等于 `'https://example.com/some/path/more/path/file.txt'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L43)

<a id="operand-31ff83ef9a83b1a"></a> `test_sanity_check_urllib_behavior`。测试断言要求 `joined` 等于 `'more/path/file.txt'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_artifacts.py#L46)

<a id="operand-361819d8c76bb99"></a> `test_segmented_reduce`。测试断言要求 `input_array.ndim` 等于 `1`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L31)

<a id="operand-623fb3a449f6841"></a> `test_segmented_reduce`。测试断言要求 `offsets.dtype` 等于 `np.dtype(offset_dtype)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L43)

<a id="operand-c98366b29af259b"></a> `test_segmented_reduce`。测试断言要求 `cp.all(start_offsets <= end_offsets)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L44)

<a id="operand-0e8744bbcefb018"></a> `test_segmented_reduce`。测试断言要求 `end_offsets[-1]` 等于 `sz`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L45)

<a id="operand-1a0929d5da824fd"></a> `test_segmented_reduce`。测试断言要求 `cp.all(d_out == d_expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_reduce.py#L66)

<a id="operand-5c386feaa978bd8"></a> `test_struct_field_order_matters`。测试断言要求 `SumAndCount._type_descriptor` 不等于 `CountAndSum._type_descriptor`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L498)

<a id="operand-a2b2eab68f66019"></a> `test_struct_field_order_matters`。测试断言要求 `hash(SumAndCount._type_descriptor)` 不等于 `hash(CountAndSum._type_descriptor)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L501)

<a id="operand-5c58e92560fac84"></a> `test_struct_field_order_matters`。测试断言要求 `len(cache)` 等于 `2`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L508)

<a id="operand-f981d1e04941db4"></a> `test_struct_field_order_matters`。测试断言要求 `cache[SumAndCount._type_descriptor]` 等于 `'sum_first'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L509)

<a id="operand-5eddd2fdbc47e12"></a> `test_struct_field_order_matters`。测试断言要求 `cache[CountAndSum._type_descriptor]` 等于 `'count_first'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L510)

<a id="operand-f56b4036248016d"></a> `test_tile_load_smem_accounting_is_c_stage`。测试断言要求 `op.smem_bytes(_ArgTensor(), (64, 128, 64), (64, 32))` 等于 `EpiSmemBytes(c_stage=64 * 32 * 4)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_epi_ops.py#L51)

<a id="operand-c10fe47343c7318"></a> `test_tile_store_smem_bytes_are_d_staged`。测试断言要求 `op.smem_bytes(_ArgTensor(), (64, 128, 64), (64, 32))` 等于 `EpiSmemBytes(d_stage=64 * 32 * 4)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_epi_ops.py#L42)

<a id="operand-3c84de5cf9254a5"></a> `test_top_k_sampling_fi_trace`。测试断言要求 `defn['axes']['vocab_size']['value']` 等于 `128256`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L235)

<a id="operand-144d37d170358a0"></a> `test_top_k_sampling_fi_trace`。测试断言要求 `defn['inputs']['probs']['shape']` 等于 `['batch_size', 'vocab_size']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L236)

<a id="operand-bc22c2f93cee3d0"></a> `test_top_k_sampling_fi_trace`。测试断言要求 `defn['outputs']['samples']['dtype']` 等于 `'int64'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L237)

<a id="operand-190441426730293"></a> `test_top_k_top_p_sampling_fi_trace`。测试断言要求 `defn['axes']['vocab_size']['value']` 等于 `129280`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L264)

<a id="operand-642cadaa9de981c"></a> `test_top_k_top_p_sampling_fi_trace`。测试断言要求 `'top_k'` 属于 `defn['inputs']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L265)

<a id="operand-9bbe9f22ea949da"></a> `test_top_k_top_p_sampling_fi_trace`。测试断言要求 `'top_p'` 属于 `defn['inputs']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L266)

<a id="operand-3d2eddccfe70b2f"></a> `test_top_p_sampling_fi_trace`。测试断言要求 `defn['axes']['vocab_size']['value']` 等于 `151936`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L250)

<a id="operand-4f61a5b0b054641"></a> `test_trace_default_check`。测试断言要求 `default_tolerances(torch.bfloat16)` 等于 `(0.01, 0.01)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L49)

<a id="operand-25a5ad5bb9b8d6b"></a> `test_trace_default_check`。测试断言要求 `default_check([ref], [actual])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L53)

<a id="operand-1ded328e75969db"></a> `test_trace_default_check`。测试断言要求 `default_check({'out': ref}, {'out': actual})`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L54)

<a id="operand-d028be00b7eb051"></a> `test_trace_default_check`。测试断言要求 以下条件不成立（`default_check([ref], [opposite], rtol=10.0, atol=10.0, max_mismatch_pct=100.0, min_cos_sim=0.99)`）。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L57)

<a id="operand-77661cf2663f919"></a> `test_trace_default_check`。测试断言要求 `default_check([ref_int], [actual_int], max_mismatch_pct=34.0)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L68)

<a id="operand-a7d8a79cd6f9142"></a> `test_trace_default_check`。测试断言要求 `standard_check([ref], [actual])`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L69)

<a id="operand-3b03cca487f1896"></a> `test_transform_iterator_future_annotations`。测试断言要求 `int(d_out.get()[0])` 等于 `expected`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_deferred_annotations.py#L36)

<a id="operand-f8a24fe70517da7"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。测试断言要求 `dense['name'].startswith('trtllm_batch_decode_mla_dense')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L643)

<a id="operand-a465a1a9ee4f2d9"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。测试断言要求 `dense['inputs']['query']['shape']` 等于 `['batch_size', 'q_len_per_request', 'num_heads', 'head_dim_qk']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L644)

<a id="operand-aa43b055bb8406b"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。测试断言要求 `dense['outputs']['output']['shape']` 等于 `['batch_size', 'q_len_per_request', 'num_heads', 'kv_lora_rank']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L650)

<a id="operand-5837966bba01b1a"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。测试断言要求 `ragged['name'].startswith('trtllm_batch_decode_mla_ragged')`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L668)

<a id="operand-4c4d8c4d17d0a4f"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。测试断言要求 `ragged['inputs']['query']['shape']` 等于 `['num_tokens', 'num_heads', 'head_dim_qk']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L669)

<a id="operand-f7016ed9f03336f"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。测试断言要求 `ragged['outputs']['output']['shape']` 等于 `['num_tokens', 'num_heads', 'kv_lora_rank']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L674)

<a id="operand-d17ae915c85b874"></a> `test_trtllm_batch_decode_mla_fi_trace_dense_and_ragged`。测试断言要求 `ragged['inputs']['max_q_len']['shape']` 对象是 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L679)

<a id="operand-5c2cb6aff91152b"></a> `test_tuple_construction_in_zip_iterator`。测试断言要求 `result['position']['x']` 等于 `expected_x`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L433)

<a id="operand-5bac2608bcb1896"></a> `test_tuple_construction_in_zip_iterator`。测试断言要求 `result['position']['y']` 等于 `expected_y`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L434)

<a id="operand-6237077ac23dcf8"></a> `test_tuple_construction_in_zip_iterator`。测试断言要求 `result['color']['r']` 等于 `expected_r`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L435)

<a id="operand-81781983107917a"></a> `test_tuple_construction_in_zip_iterator`。测试断言要求 `result['color']['g']` 等于 `expected_g`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L436)

<a id="operand-c454d1f1891860a"></a> `test_tuple_construction_in_zip_iterator`。测试断言要求 `result['color']['b']` 等于 `expected_b`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_nested_struct.py#L437)

<a id="operand-bfe2cb73f6778e9"></a> `test_unary_transform_of_permutation_iterator`。测试断言要求 `cp.all(d_out == expected)`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_permutation_iterator.py#L135)

<a id="operand-cd13f455b9cea47"></a> `test_update_topology_diffs_ranks`。测试断言要求 `added` 对象不同于 `None`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/nixl_ep/test_fleet_mock.py#L222)

<a id="operand-128321e740c2e29"></a> `test_usecase_deepseek_mla_decode`。测试断言要求 `defn['axes']['num_qo_heads']['value']` 等于 `num_qo_heads`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L571)

<a id="operand-863a0309e76c797"></a> `test_usecase_deepseek_mla_decode`。测试断言要求 `defn['axes']['head_dim_ckv']['value']` 等于 `head_dim_ckv`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L572)

<a id="operand-a48f8f80851774b"></a> `test_usecase_deepseek_mla_decode`。测试断言要求 `defn['axes']['head_dim_kpe']['value']` 等于 `head_dim_kpe`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L573)

<a id="operand-639c0bb6aab5939"></a> `test_usecase_deepseek_mla_decode`。测试断言要求 `defn['axes']['page_size']['value']` 等于 `page_size`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L574)

<a id="operand-bf0650b92db6bfd"></a> `test_usecase_deepseek_mla_decode`。测试断言要求 `defn['axes']['batch_size']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L575)

<a id="operand-ea6869c8599f998"></a> `test_usecase_deepseek_mla_decode`。测试断言要求 `defn['outputs']['output']['shape']` 等于 `['batch_size', 'num_qo_heads', 'head_dim_ckv']`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L578)

<a id="operand-a1d4d7c9a0c69ec"></a> `test_usecase_deepseek_mla_decode`。测试断言要求 `json.loads(json.dumps(defn))['axes']['head_dim_ckv']['value']` 等于 `512`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L586)

<a id="operand-ea65d43a6f7002c"></a> `test_usecase_llama31_decode_step`。测试断言要求 `defn['axes']['batch_size']['type']` 等于 `'var'`。失败时先比较对应输入、输出或状态，测试定义本身不提供执行结果。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L505)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-48e870b2a)
